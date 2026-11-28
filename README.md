# University Notifications System
### A Publish–Subscribe Application for Distributed Systems

## 1. Project Overview

The University Notifications System is a web-based application developed as a practical implementation of the **Publish–Subscribe (Pub/Sub) communication model** studied in Distributed Systems.

The system allows teachers to publish announcements through specific notification channels, while students can subscribe to the channels they are interested in and receive new notifications instantly.

The application demonstrates event-driven communication and logical decoupling between publishers and subscribers.

## 2. Project Objectives

- Apply the Publish–Subscribe communication model.
- Demonstrate event-driven architecture.
- Enable real-time notification delivery.
- Separate publishers (teachers) from subscribers (students).
- Organize notifications into independent channels.

## 3. Main Features

### Student Features
- Create a student account and log in.
- View available notification channels.
- Subscribe to and unsubscribe from channels.
- Receive real-time notifications from subscribed channels.
- View notification history.

### Teacher Features
- Create a teacher account and log in.
- Publish notifications to available channels.
- View previously published notifications.

### Notification Channels

The system includes two default channels:

1. **Exam Updates:** Examination announcements and schedule updates.
2. **Assignment Deadline:** Assignment announcements and submission deadlines.

## 4. Distributed Systems Concepts

### Publish–Subscribe Model

The application follows the Publish–Subscribe model:

- **Publishers:** Teachers who create and publish notifications.
- **Subscribers:** Students who subscribe to notification channels.
- **Channels / Topics:** Categories used to organize notifications.
- **Events:** New notifications published by teachers.
- **Message Delivery:** Notifications are delivered to subscribed students in real time.

### Decoupled Communication

Teachers publish notifications without needing to know which students are subscribed to a channel.

Students receive notifications based on their subscriptions without directly communicating with teachers.

This demonstrates logical decoupling between publishers and subscribers.

### Event-Driven Communication

When a teacher publishes a notification, the application stores it in the database and emits a `new_notification` event through Flask-SocketIO.

Connected students who have joined the corresponding channel room receive the event instantly.

## 5. System Architecture

The application consists of the following components:

1. **Frontend Layer:** HTML, CSS, and JavaScript interfaces for students and teachers.
2. **Application Layer:** Flask routes handle authentication, subscriptions, and notification publishing.
3. **Real-Time Communication Layer:** Flask-SocketIO manages real-time events and channel rooms.
4. **Database Layer:** SQLite stores users, channels, subscriptions, and notifications.

### Notification Workflow

1. A teacher logs in.
2. The teacher selects a notification channel and publishes a message.
3. The application stores the notification in SQLite.
4. Flask-SocketIO emits a `new_notification` event to the corresponding channel room.
5. Subscribed students connected to that room receive the notification instantly.

## 6. Technologies Used

- **Python:** Main programming language.
- **Flask:** Web application framework.
- **Flask-SocketIO:** Real-time bidirectional communication.
- **SQLite:** Database management.
- **HTML:** Web page structure.
- **CSS:** User interface styling.
- **JavaScript:** Client-side functionality and Socket.IO events.
- **Visual Studio Code:** Development environment.
- **Git and GitHub:** Version control and project hosting.

## 7. Project Structure

```text
University_Notifications_System/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── database/
│   ├── __init__.py
│   └── db.py
│
├── templates/
│   ├── login.html
│   ├── register.html
│   ├── student_dashboard.html
│   ├── teacher_dashboard.html
│   └── notifications.html
│
└── static/
    ├── css/
    │   └── style.css
    ├── js/
    └── images/
```

The SQLite database file is generated locally and is not included in the GitHub repository.

## 8. Installation and Setup

### Prerequisites

- Python installed.
- Git installed.
- Visual Studio Code (recommended).

### Step 1: Clone the Repository

```bash
git clone https://github.com/hagerwaheed-bit/University-Notifications-System.git
cd University-Notifications-System

### Step 2: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 3: Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Initialize the Database

```bash
python -m database.db
```

This command creates the SQLite database, required tables, default notification channels, and demo accounts.

### Step 6: Run the Application

```bash
python app.py
```

Open the application in your browser:

http://127.0.0.1:5000

## 9. Demo Accounts

The application creates the following demo accounts during database initialization:

| Account | Email | Password |
|---|---|---|
| Student | student@university.com | Student123 |
| Teacher | teacher@university.com | Teacher123 |

Users can also register new student or teacher accounts through the registration page.

## 10. Database Design

The application uses four main tables:

- **users:** Stores user information, hashed passwords, and account roles.
- **channels:** Stores notification channel names and descriptions.
- **subscriptions:** Stores the relationship between students and subscribed channels.
- **notifications:** Stores published notification messages and their associated channels and teachers.

## 11. Project Scope and Limitations

This project demonstrates the Publish–Subscribe model and real-time event-driven communication using Flask-SocketIO rooms within a single Flask application instance.

It uses SQLite for persistent storage and does not currently implement an external message broker such as RabbitMQ or Apache Kafka, or a multi-server distributed deployment.

## 12. Conclusion

The University Notifications System demonstrates how the Publish–Subscribe model can be applied to a university notification platform.

By using channels, subscriptions, event-driven communication, and real-time message delivery, the application provides a practical example of important Distributed Systems concepts.