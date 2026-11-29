
from flask import Flask, render_template, request, session, redirect, url_for, jsonify
from werkzeug.security import check_password_hash, generate_password_hash
from database.db import get_db_connection
import os

# Initialize Flask application
app = Flask(__name__)

# Secret key for sessions
app.config["SECRET_KEY"] = os.environ.get(
    "SECRET_KEY",
    "development_key_change_before_deployment"
)


# Home Route - Login Page
@app.route("/")
def home():
    if "user_id" in session:

        if session["user_role"] == "student":
            return redirect(url_for("student_dashboard"))

        elif session["user_role"] == "teacher":
            return redirect(url_for("teacher_dashboard"))

    return render_template("login.html")

# Student Registration Route

# User Registration Route
@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        confirm_password = request.form.get("confirm_password", "")
        role = request.form.get("role", "").strip()

        # Check empty fields
        if not name or not email or not password or not confirm_password or not role:
            return render_template(
                "register.html",
                message="Please fill in all fields.",
                message_type="error"
            )

        # Validate account type
        if role not in ["student", "teacher"]:
            return render_template(
                "register.html",
                message="Please select a valid account type.",
                message_type="error"
            )

        # Check email format
        if "@" not in email or "." not in email.split("@")[-1]:
            return render_template(
                "register.html",
                message="Please enter a valid email address.",
                message_type="error"
            )

        # Check password length
        if len(password) < 8:
            return render_template(
                "register.html",
                message="Password must be at least 8 characters.",
                message_type="error"
            )

        # Check password confirmation
        if password != confirm_password:
            return render_template(
                "register.html",
                message="Passwords do not match.",
                message_type="error"
            )

        connection = get_db_connection()

        # Check if email already exists
        existing_user = connection.execute(
            "SELECT id FROM users WHERE email = ?",
            (email,)
        ).fetchone()

        if existing_user:
            connection.close()
            return render_template(
                "register.html",
                message="This email is already registered.",
                message_type="error"
            )

        # Hash password
        hashed_password = generate_password_hash(password)

        # Create new account with selected role
        connection.execute(
            """
            INSERT INTO users (name, email, password, role)
            VALUES (?, ?, ?, ?)
            """,
            (name, email, hashed_password, role)
        )

        connection.commit()
        connection.close()

        return redirect(url_for("home"))

    return render_template("register.html")


# Login Route
@app.route("/login", methods=["POST"])
def login():

    email = request.form.get("email", "").strip().lower()
    password = request.form.get("password")
    role = request.form.get("role", "").strip().lower()

    connection = get_db_connection()

    user = connection.execute(
        "SELECT * FROM users WHERE email = ?",
        (email,)
    ).fetchone()

    connection.close()

    if user and user["role"] == role and check_password_hash(
        user["password"], password
    ):

        session["user_id"] = user["id"]
        session["user_name"] = user["name"]
        session["user_role"] = user["role"]

        if role == "student":
            return redirect(url_for("student_dashboard"))

        elif role == "teacher":
         return redirect(url_for("teacher_dashboard"))
            

    return render_template(
        "login.html",
        message="Invalid email, password, or account type.",
        message_type="error"
    )



# Student Dashboard Route
@app.route("/student-dashboard")
def student_dashboard():

    if "user_id" not in session or session.get("user_role") != "student":
        return redirect(url_for("home"))

    connection = get_db_connection()

    # Get all available channels
    channels = connection.execute(
        "SELECT * FROM channels"
    ).fetchall()

    # Get student's subscriptions
    subscriptions = connection.execute(
        "SELECT channel_id FROM subscriptions WHERE user_id = ?",
        (session["user_id"],)
    ).fetchall()

    # Get subscription count
    subscription_count = len(subscriptions)

    # Get notifications from subscribed channels only
    notification_count = connection.execute(
        """
        SELECT COUNT(*)
        FROM notifications
        JOIN subscriptions
            ON notifications.channel_id = subscriptions.channel_id
        WHERE subscriptions.user_id = ?
        """,
        (session["user_id"],)
    ).fetchone()[0]

    connection.close()

    # Store subscribed channel IDs
    subscribed_channel_ids = [
        subscription["channel_id"] for subscription in subscriptions
    ]

    return render_template(
        "student_dashboard.html",
        channels=channels,
        subscribed_channel_ids=subscribed_channel_ids,
        subscription_count=subscription_count,
        notification_count=notification_count
    )

# Teacher Dashboard Route
@app.route("/teacher-dashboard")
def teacher_dashboard():

    if "user_id" not in session or session.get("user_role") != "teacher":
        return redirect(url_for("home"))

    connection = get_db_connection()

    # Get notifications published by the current teacher
    notifications = connection.execute(
        """
        SELECT
            notifications.*,
            channels.name AS channel_name
        FROM notifications
        JOIN channels
            ON notifications.channel_id = channels.id
        WHERE notifications.publisher_id = ?
        ORDER BY notifications.created_at DESC
        """,
        (session["user_id"],)
    ).fetchall()

    connection.close()

    return render_template(
        "teacher_dashboard.html",
        notifications=notifications
    )

# Student Notifications Route
@app.route("/notifications")
def notifications_page():

    # Check if the user is a student
    if "user_id" not in session or session.get("user_role") != "student":
        return redirect(url_for("home"))

    connection = get_db_connection()

    # Get notifications from subscribed channels only
    notifications = connection.execute(
        """
        SELECT
            notifications.*,
            channels.name AS channel_name
        FROM notifications
        JOIN channels
            ON notifications.channel_id = channels.id
        JOIN subscriptions
            ON channels.id = subscriptions.channel_id
        WHERE subscriptions.user_id = ?
        ORDER BY notifications.created_at DESC
        """,
        (session["user_id"],)
    ).fetchall()

    connection.close()

    return render_template(
        "notifications.html",
        notifications=notifications
    )
# API: Get latest notifications for the logged-in student
@app.route("/api/notifications")
def get_notifications():

    if "user_id" not in session or session.get("user_role") != "student":
        return jsonify({"error": "Unauthorized"}), 401

    connection = get_db_connection()

    notifications = connection.execute(
        """
        SELECT
            notifications.id,
            notifications.title,
            notifications.message,
            notifications.created_at,
            channels.name AS channel_name
        FROM notifications
        JOIN channels
            ON notifications.channel_id = channels.id
        JOIN subscriptions
            ON channels.id = subscriptions.channel_id
        WHERE subscriptions.user_id = ?
        ORDER BY notifications.created_at DESC
        LIMIT 20
        """,
        (session["user_id"],)
    ).fetchall()

    connection.close()

    return jsonify([
        {
            "id": n["id"],
            "title": n["title"],
            "message": n["message"],
            "channel": n["channel_name"],
            "created_at": n["created_at"]
        }
        for n in notifications
    ])

# Subscribe / Unsubscribe Route
@app.route("/toggle-subscription/<int:channel_id>", methods=["POST"])
def toggle_subscription(channel_id):

    if "user_id" not in session or session.get("user_role") != "student":
        return redirect(url_for("home"))

    user_id = session["user_id"]

    connection = get_db_connection()

    # Check if the subscription already exists
    subscription = connection.execute(
        """
        SELECT * FROM subscriptions
        WHERE user_id = ? AND channel_id = ?
        """,
        (user_id, channel_id)
    ).fetchone()

    # Check if the channel exists
    channel = connection.execute(
        "SELECT id FROM channels WHERE id = ?",
        (channel_id,)
    ).fetchone()

    if channel is None:
        connection.close()
        return redirect(url_for("student_dashboard"))

    if subscription:
        # Unsubscribe
        connection.execute(
            """
            DELETE FROM subscriptions
            WHERE user_id = ? AND channel_id = ?
            """,
            (user_id, channel_id)
        )

    else:
        # Subscribe
        connection.execute(
            """
            INSERT INTO subscriptions (user_id, channel_id)
            VALUES (?, ?)
            """,
            (user_id, channel_id)
        )

    connection.commit()
    connection.close()

    return redirect(url_for("student_dashboard"))

# Publish Notification Route
@app.route("/publish-notification", methods=["POST"])
def publish_notification():

    # Check if the user is a teacher
    if "user_id" not in session or session.get("user_role") != "teacher":
        return redirect(url_for("home"))

    # Get form data
    channel_id = request.form.get("channel_id")
    title = request.form.get("title")
    message = request.form.get("message")

    # Validate form data
    if not channel_id or not title or not message:
        return redirect(url_for("teacher_dashboard"))

    connection = get_db_connection()

    # Check if the selected channel exists
    channel = connection.execute(
        "SELECT id FROM channels WHERE id = ?",
        (channel_id,)
    ).fetchone()

    if channel is None:
        connection.close()
        return redirect(url_for("teacher_dashboard"))

    # Save notification in database
    connection.execute(
        """
        INSERT INTO notifications
        (title, message, channel_id, publisher_id)
        VALUES (?, ?, ?, ?)
        """,
        (title, message, channel_id, session["user_id"])
    )

    connection.commit()

    # Get channel information
    channel_name = connection.execute(
        "SELECT name FROM channels WHERE id = ?",
        (channel_id,)
    ).fetchone()["name"]

    connection.close()

    

    return redirect(url_for("teacher_dashboard"))

# Logout Route
@app.route("/logout")
def logout():

    session.clear()

    return redirect(url_for("home"))


# Run Server
if __name__ == "__main__":
    app.run(debug=True)
