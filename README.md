# Leave Management System

A backend Leave Management System built using **FastAPI**, **SQLAlchemy**, **JWT Authentication**, and **MySQL**. This project provides secure leave management with role-based access control for employees and managers.

---

## Features

### Authentication
- Employee Registration
- Employee Login
- JWT Authentication
- Password Hashing using bcrypt
- Company Email Validation

### Employee Features
- Apply for Leave
- View My Leave Requests
- Cancel Pending Leave

### Manager Features
- View Pending Leave Requests
- Approve Leave Requests
- Reject Leave Requests
- Department-based Leave Approval

### Security
- JWT Token Authentication
- Password Hashing
- Role-based Authorization
- Department-based Authorization
- Response Models using Pydantic

---

## Tech Stack

- Python
- FastAPI
- SQLAlchemy
- MySQL
- JWT (python-jose)
- Passlib (bcrypt)
- Pydantic
- Uvicorn

---

## Project Structure

```
leave_management_project/
│
├── app/
│   ├── auth.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── utils.py
│   ├── main.py
│   └── routers/
│       ├── auth.py
│       └── leave.py
│
├── .env
├── .gitignore
├── README.md
├── requirements.txt
└── generate_hash.py
```

---

## Installation

### Clone the repository

```bash
git clone https://github.com/Syed450/leave-management-fastapi.git
```

### Navigate to the project

```bash
cd leave-management-fastapi
```

### Create a virtual environment

```bash
python -m venv .venv
```

### Activate the virtual environment

Windows:

```bash
.venv\Scripts\activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Configure Environment Variables

Create a `.env` file and add:

```
DATABASE_URL=your_database_url
SECRET_KEY=your_secret_key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60
```

### Run the server

```bash
python -m uvicorn app.main:app --reload
```

---

## API Endpoints

### Authentication

- POST `/register`
- POST `/login`

### Employee

- POST `/apply_leave`
- GET `/my-leaves`
- DELETE `/leave/{leave_id}`

### Manager

- GET `/manager/pending-leaves`
- PUT `/leave/{leave_id}/approve`
- PUT `/leave/{leave_id}/reject`

---

## Project Workflow

```
Employee
     │
     ▼
Register/Login
     │
     ▼
Apply Leave
     │
     ▼
Pending
     │
     ▼
Manager Login
     │
     ▼
Approve / Reject
```

---

## Future Enhancements

- Admin Dashboard
- Attendance Management
- Leave Balance Tracking
- Email Notifications
- React Frontend
- Docker Deployment
- CI/CD Pipeline

---

## Author

**Syed Harshad Basha**

GitHub: https://github.com/Syed450

---

## License

This project is created for learning and portfolio purposes.
