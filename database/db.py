
import sqlite3
from pathlib import Path
from werkzeug.security import generate_password_hash

# Database file location
BASE_DIR = Path(__file__).resolve().parent
DATABASE_PATH = BASE_DIR / "university.db"


# Connect to database
def get_db_connection():
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row

    # Enable foreign key constraints
    connection.execute("PRAGMA foreign_keys = ON")

    return connection

# Initialize database
def init_db():

    connection = get_db_connection()
    cursor = connection.cursor()

    # Users Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            role TEXT NOT NULL CHECK(role IN ('student', 'teacher'))
        )
    """)

    # Channels Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS channels (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT UNIQUE NOT NULL,
            description TEXT
        )
    """)

    # Subscriptions Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS subscriptions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            channel_id INTEGER NOT NULL,
            UNIQUE(user_id, channel_id),
            FOREIGN KEY(user_id) REFERENCES users(id),
            FOREIGN KEY(channel_id) REFERENCES channels(id)
        )
    """)

    # Notifications Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS notifications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            message TEXT NOT NULL,
            channel_id INTEGER NOT NULL,
            publisher_id INTEGER NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY(channel_id) REFERENCES channels(id),
            FOREIGN KEY(publisher_id) REFERENCES users(id)
        )
    """)

    # Insert default channels
    cursor.execute("""
        INSERT OR IGNORE INTO channels (name, description)
        VALUES (?, ?)
    """, (
        "Exam Updates",
        "Important examination announcements and schedule updates."
    ))

    cursor.execute("""
        INSERT OR IGNORE INTO channels (name, description)
        VALUES (?, ?)
    """, (
        "Assignment Deadline",
        "Assignment announcements and submission deadlines."
    ))

    # Create demo accounts if they don't exist
    demo_users = [
        (
            "Demo Student",
            "student@university.com",
            generate_password_hash("Student123"),
            "student"
        ),
        (
            "Demo Teacher",
            "teacher@university.com",
            generate_password_hash("Teacher123"),
            "teacher"
        )
    ]

    for user in demo_users:
        cursor.execute("""
            INSERT OR IGNORE INTO users
            (name, email, password, role)
            VALUES (?, ?, ?, ?)
        """, user)

    connection.commit()
    connection.close()

    print("Database initialized successfully!")


if __name__ == "__main__":
    init_db()
