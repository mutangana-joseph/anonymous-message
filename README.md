# Anonymous Message

## Purpose

Anonymous Message is a small learning project built to practice sending and retrieving data through an API.

The project imitates a simple anonymous messaging application. It allows a user to submit a message, store it in an Oracle Database, and retrieve previously submitted messages.

The main focus is understanding how the frontend, backend, and database communicate using Flask, JavaScript Fetch API, and Oracle Database.

## Technologies Used

- **HTML** – Page structure.
- **CSS** – Styling and layout.
- **JavaScript** – Frontend functionality and Fetch API.
- **Python / Flask** – Backend application and API endpoints.
- **Oracle Database 21c XE** – Data storage and retrieval.
- **python-oracledb** – Connecting Python to Oracle Database.

## Project Structure

```text
anonymous-message/
│
├── app/
│   ├── __init__.py
│   │
│   ├── routes/
│   │   ├── __init__.py
│   │   ├── home.py
│   │   └── message.py
│   │
│   ├── database/
│   │   ├── connection.py
│   │   └── repository.py
│   │
│   ├── templates/
│   │   └── home.html
│   │
│   └── static/
│       ├── css/
│       │   └── style.css
│       │
│       └── js/
│           └── script.js
│
└── ...
```

## How It Works

The application follows this communication flow:

```text
JavaScript (Frontend)
        |
        | HTTP Request (POST / GET)
        v
Flask API (Backend)
        |
        v
Repository Layer
        |
        v
Oracle Stored Procedures
        |
        v
Oracle Database
```

1. A user enters a message in the frontend.
2. JavaScript sends the message to the Flask API using an HTTP POST request.
3. Flask validates the submitted message.
4. The repository layer handles communication with the database.
5. Oracle stores the message.
6. JavaScript sends an HTTP GET request to retrieve stored messages.
7. The retrieved messages are displayed dynamically on the page.

## What We Have Achieved

- Created a Flask application using the application factory pattern.
- Organized the application using Flask Blueprints.
- Created an Oracle Database pluggable database for the project.
- Created the application database user and message table.
- Implemented Oracle stored procedures for inserting and retrieving messages.
- Established a connection between Python and Oracle Database.
- Created a repository layer to handle database operations.
- Implemented separate POST and GET API endpoints.
- Added basic message validation on the backend.
- Used JavaScript Fetch API to communicate with the Flask API.
- Processed JSON responses using JavaScript Promises.
- Dynamically created HTML elements to display retrieved messages.
- Added success and error feedback for message submissions.
- Updated the displayed messages after successful submissions without reloading the page.

## Learning Focus

This project provides practical experience with:

- HTTP methods (POST and GET).
- REST API communication.
- JSON request and response handling.
- JavaScript Fetch API and Promises.
- Flask routing and Blueprints.
- Separation of responsibilities using a repository layer.
- Oracle SQL and PL/SQL stored procedures.
- Python database connectivity.
- DOM manipulation using JavaScript.