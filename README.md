# 🎓 University Notifications System

A web-based notification management system designed to improve communication between university teachers and students through a **Publish–Subscribe Model**.

The system allows teachers to publish announcements to specific channels, while students can subscribe to the channels they are interested in and receive relevant notifications.

## 🌐 Live Demo

**[Visit University Notifications System](https://hagerwaheed2.pythonanywhere.com/)**

## 📌 Project Overview

The University Notifications System provides a centralized platform for sharing important university updates, including exam announcements, assignment deadlines, and other academic notifications.

It follows the **Publish–Subscribe (Pub/Sub) Communication Model**, ensuring that students receive notifications only from the channels they have subscribed to.

## ✨ Features

### 👨‍🏫 Teacher
- Secure login and registration.
- View available notification channels.
- Publish notifications to selected channels.
- Send announcements to subscribed students.

### 👨‍🎓 Student
- Secure login and registration.
- Browse available notification channels.
- Subscribe to and manage channels.
- View notifications from subscribed channels.
- Receive new notifications through automatic polling.

### 🔔 Notification System
- Channel-based notification distribution.
- Notifications stored in an SQLite database.
- Automatic notification updates without manually refreshing the page.

## 🛠️ Technologies Used

- **Backend:** Python, Flask
- **Frontend:** HTML, CSS, JavaScript
- **Database:** SQLite
- **Communication Model:** Publish–Subscribe (Pub/Sub)
- **Deployment:** PythonAnywhere
- **Version Control:** Git & GitHub

## 🏗️ System Architecture

The system follows a Publish–Subscribe architecture:

1. Teachers act as Publishers.
2. Notification Channels organize announcements by topic.
3. Students act as Subscribers.
4. Students receive notifications from their subscribed channels.

## 🚀 Installation and Setup

Follow these steps to run the project locally.

### 1. Clone the Repository

```bash
git clone https://github.com/hagerwaheed-bit/University-Notifications-System.git
```

### 2. Navigate to the Project Directory

```bash
cd University-Notifications-System
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Initialize the Database

```bash
python -m database.db
```

### 5. Run the Application

```bash
python app.py
```

### 6. Open in Browser

```text
http://127.0.0.1:5000
```

## 🔑 Demo Accounts

Use the following accounts to explore the system:

| Role | Email | Password |
|---|---|---|
| Student | student@university.com | Student123 |
| Teacher | teacher@university.com | Teacher123 |

## 📂 Project Structure

```text
University-Notifications-System/
│
├── app.py
├── requirements.txt
├── README.md
│
├── database/
│   ├── __init__.py
│   └── db.py
│
├── static/
│   └── css/
│       └── style.css
│
└── templates/
    ├── login.html
    ├── register.html
    ├── student_dashboard.html
    ├── teacher_dashboard.html
    └── notifications.html
```

## 🎯 Project Objective

The main objective is to provide an organized and efficient communication platform within universities using the Publish–Subscribe model, reducing information overload and ensuring that students receive relevant academic updates.

## 👩‍💻 Developed By

**University Notifications System – Software Project**

GitHub Repository:  
https://github.com/hagerwaheed-bit/University-Notifications-System
