# Secure Banking Microservices Platform

A scalable banking backend system built using FastAPI, PostgreSQL, JWT Authentication, and Microservices Architecture.

---

## 🚀 Features

- JWT Authentication
- API Gateway
- Account Management
- Fund Transfer
- Balance Check API
- Idempotent Transactions
- PostgreSQL Integration
- Secure Protected APIs
- Microservices Communication
- Swagger API Documentation

---

## 🏗️ Architecture

Client → API Gateway → Microservices

Services included:

- Auth Service
- Account Service
- Transaction Service
- API Gateway

---

## 🛠️ Tech Stack

- Python
- FastAPI
- PostgreSQL
- SQLAlchemy
- JWT Authentication
- Uvicorn
- Git & GitHub

---

## 📂 Project Structure

```text
banking-microservices/
│
├── account-service/
├── transaction-service/
├── auth-service/
├── api-gateway/
└── README.md
```

---

## 🔐 Authentication Flow

1. User logs in using Auth Service
2. JWT token is generated
3. Token is validated at API Gateway
4. Protected APIs are accessible only with valid token

---

## 📌 APIs

### Auth Service

- POST `/login`

### Account Service

- POST `/account/create`
- GET `/account/{id}/balance`

### Transaction Service

- POST `/transfer`

---

## ▶️ Run Services

### Account Service

```bash
uvicorn app.main:app --reload --port 8001
```

### Transaction Service

```bash
uvicorn app.main:app --reload --port 8002
```

### Auth Service

```bash
uvicorn app.main:app --reload --port 8003
```

### API Gateway

```bash
uvicorn app.main:app --reload --port 8000
```

---

## 🔥 Future Enhancements

- Docker & Docker Compose
- Redis Caching
- Kafka/RabbitMQ
- Role-Based Access Control (RBAC)
- Refresh Tokens
- Kubernetes Deployment
- Monitoring & Logging

---

## 👨‍💻 Author

Harikrishna Kuruva
