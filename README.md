# 🚀 Enterprise Microservice System

> A production-inspired **FastAPI Microservice Architecture** built with JWT Authentication, Docker, Docker Compose, and secure Service-to-Service Communication.

<p align="center">

![Python](https://img.shields.io/badge/Python-3.14-blue?style=for-the-badge&logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-0.138-009688?style=for-the-badge&logo=fastapi)
![Docker](https://img.shields.io/badge/Docker-Enabled-2496ED?style=for-the-badge&logo=docker)
![SQLite](https://img.shields.io/badge/SQLite-Database-003B57?style=for-the-badge&logo=sqlite)
![License](https://img.shields.io/badge/License-MIT-success?style=for-the-badge)

</p>

---

# 📌 Overview

Enterprise Microservice System is a backend project inspired by real-world production architectures. Instead of keeping everything inside a single application, the project is divided into two independent FastAPI services that communicate securely through Docker's internal network.

The project demonstrates authentication, service-to-service communication, Docker containerization, environment configuration, and clean backend architecture.

---

# ✨ Features

## 👤 User Service

- User Registration
- JWT Authentication
- Login System
- Password Hashing
- Protected Routes
- User Profile APIs

## 📦 Order Service

- Create Orders
- Get Orders
- Verify Users Before Order Creation
- Independent Database

## 🔐 Security

- JWT Authentication
- Password Hashing
- Protected Endpoints
- Service Validation

## 🐳 Docker

- Dockerized User Service
- Dockerized Order Service
- Docker Compose
- Internal Docker Network
- Persistent SQLite Databases

---

# 🏗️ Architecture

```text
                   Client
                      │
      ┌───────────────┴───────────────┐
      │                               │
      ▼                               ▼
+----------------+           +----------------+
| User Service   |◄──────────| Order Service  |
+----------------+           +----------------+
        │                             │
        ▼                             ▼
   SQLite DB                     SQLite DB

        └──────── Docker Network ────────┘
```
```
<p align="center">
<img src="docs/architecture.png" width="900">
</p>
```
---

# 📂 Project Structure

```text
Enterprise-Microservice-System/

│
├── user_service/
│   ├── routers/
│   ├── middleware/
│   ├── services/
│   ├── utils/
│   ├── Dockerfile
│   └── main.py
│
├── order_service/
│   ├── routers/
│   ├── middleware/
│   ├── services/
│   ├── utils/
│   ├── Dockerfile
│   └── main.py
│
├── docker-compose.yml
│
└── README.md
```

---

# ⚙️ Tech Stack

| Technology | Usage |
|------------|-------|
| Python 3.14 | Programming Language |
| FastAPI | Backend Framework |
| SQLite | Database |
| SQLAlchemy | ORM |
| JWT | Authentication |
| Docker | Containerization |
| Docker Compose | Multi-Container Management |
| Git & GitHub | Version Control |

---

# 🔄 Workflow

```text
Register User
      │
      ▼
Login
      │
      ▼
Receive JWT Token
      │
      ▼
Access Protected Routes
      │
      ▼
Create Order
      │
      ▼
Order Service verifies User
      │
      ▼
Order Created ✅
```

---

# 🐳 Run with Docker

Clone the repository

```bash
git clone https://github.com/your-username/Enterprise-Microservice-System.git
```

Move into the project

```bash
cd Enterprise-Microservice-System
```

Build and start all services

```bash
docker compose up --build
```

Run in detached mode

```bash
docker compose up -d
```

Stop containers

```bash
docker compose down
```

---

# 🌐 API Documentation

### User Service

```
http://localhost:8000/docs
```

### Order Service

```
http://localhost:8001/docs
```

---

# 🚀 Highlights

- ✅ Production-inspired Microservice Architecture
- ✅ JWT Authentication
- ✅ Dockerized Services
- ✅ Docker Compose
- ✅ Secure Service Communication
- ✅ Independent Databases
- ✅ Environment Configuration
- ✅ Clean Folder Structure
- ✅ FastAPI Best Practices

---

# 🔮 Future Improvements

- PostgreSQL
- Redis
- RabbitMQ
- API Gateway
- Nginx
- Kubernetes
- CI/CD Pipeline
- Unit & Integration Testing

---

# 👨‍💻 Author

**Mehfooz**

Backend Developer • Python • FastAPI • Docker • Linux

If you found this project helpful, don't forget to ⭐ the repository.