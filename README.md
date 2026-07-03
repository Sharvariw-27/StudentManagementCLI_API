# 🎓 Student Management System

A Python-based Student Management System that provides both a **Command-Line Interface (CLI)** and a **FastAPI-powered REST API** for managing student records. The project demonstrates CRUD operations, JSON file storage, modular programming, and REST API development.

---

# 📌 Project Overview

The Student Management System allows users to efficiently manage student information through two interfaces:

- **CLI (Command-Line Interface)** – A menu-driven application for local management of student records.
- **REST API (FastAPI)** – A web API that allows CRUD operations through HTTP requests with interactive Swagger documentation.

Student data is stored persistently using JSON files.

---

# ✨ Features

## CLI Features

- Add Student
- View All Students
- Search Student by ID
- Update Student Details
- Delete Student
- Save Data to JSON
- Menu-Driven Interface

## REST API Features

- Create Student
- Get All Students
- Get Student by ID
- Update Student
- Delete Student
- JSON Data Storage
- Interactive Swagger UI
- Automatic API Documentation

---

# 🛠 Technologies Used

- Python 3.x
- FastAPI
- Uvicorn
- JSON Module
- File Handling
- REST API
- Command-Line Interface (CLI)

---

# 📂 Project Structure

```text
StudentManagementCLI/
│
├── api/
│   ├── main.py
│   │
│   ├── users/
│   │   ├── main.py
│   │   ├── handlers.py
│   │   └── storage.py
│   │
│   ├── products/
│   │   ├── main.py
│   │   ├── handlers.py
│   │   └── storage.py
│   │
│   └── auth/
│       ├── main.py
│       ├── handlers.py
│       └── storage.py
│
├── main.py
├── student_manager.py
├── json_handler.py
├── students.json
├── requirements.txt
├── README.md
└── .gitignore
```

---

# 💻 CLI Usage

Run the CLI application:under StudentManagementCLI

```bash
python main.py
```

### Menu

```text
Student Management System

1. Add Student
2. View Students
3. Search Student
4. Update Student
5. Delete Student
6. Exit
```

---

# 🌐 REST API Usage

Install the required packages:

```bash
pip install -r requirements.txt
```

Run the FastAPI server:

```bash
uvicorn api.main:app --reload
```

The API will start at:

```text
http://127.0.0.1:8000
```

Swagger Documentation:

```text
http://127.0.0.1:8000/docs
```

ReDoc Documentation:

```text
http://127.0.0.1:8000/redoc
```

---

# 📡 Available API Endpoints

## Authentication

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | /auth/register | Register a User |
| POST | /auth/login | Login User |
| GET | /auth/me | Get Logged-in User |

---

## Users

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /users | Get All Users |
| POST | /users | Create User |
| PUT | /users/{id} | Update User |
| DELETE | /users/{id} | Delete User |

---

## Products

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /products | Get All Products |
| POST | /products | Create Product |
| PUT | /products/{id} | Update Product |
| DELETE | /products/{id} | Delete Product |

---

# 📥 Sample Student Record

```json
{
    "id": 1,
    "name": "Sharvari",
    "age": 20,
    "course": "Computer Engineering"
}
```

---

# 💾 Data Storage

All student records are stored in JSON format.

Example:

```json
[
    {
        "id": 1,
        "name": "Sharvari",
        "age": 20,
        "course": "Computer Engineering"
    }
]
```

---

# 🧪 Testing

## CLI

- Add Student ✔
- Search Student ✔
- Update Student ✔
- Delete Student ✔

## REST API

Tested using:

- Swagger UI
- PowerShell
- Postman

---

# 🚀 Future Enhancements

- SQLite/MySQL Database Integration
- JWT Authentication
- Password Encryption
- Search by Name
- Pagination
- Docker Support
- Unit Testing
- Role-Based Access Control
- Web Frontend

---

# 👩‍💻 Author

**Sharvari Waghale**

Backend Development Internship Project

---

# 📄 License

This project is developed for educational and internship purposes.
