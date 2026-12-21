
# ResolveAI — AI-Powered Incident Management System

[![CI](https://github.com/KousalyaBanda/ResolveAI/actions/workflows/ci.yml/badge.svg)](https://github.com/KousalyaBanda/ResolveAI/actions)
![Python](https://img.shields.io/badge/Python-3.13-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-009688)
![Docker](https://img.shields.io/badge/Docker-2496ED)
![Tests](https://img.shields.io/badge/Tests-124%20Passed-brightgreen)

## Overview

ResolveAI is a full-stack incident management and production support application that combines machine learning, rule-based intelligence and historical incident retrieval to assist developers in identifying, troubleshooting and resolving software incidents.

**[Live Demo](https://resolveai-7fzz.onrender.com) | [API Documentation](https://resolveai-7fzz.onrender.com/docs)**

> Hosted on Render's free tier. The first request after inactivity may take 50 seconds or more.

## Key Features

- **Hybrid AI Classification:** Classifies incidents across nine technical categories using TF-IDF, Naive Bayes and rule-based intelligence.
- **Intelligent Troubleshooting:** Generates context-aware recommendations, possible causes, preventive measures and escalation priorities.
- **Historical Incident Retrieval:** Finds similar resolved incidents using cosine similarity.
- **Incident Management:** Supports CRUD operations, search, filtering and incident lifecycle tracking.
- **Authentication & Authorization:** JWT authentication, Argon2 password hashing and role-based access control.
- **Analytics Dashboard:** Visualizes incident trends, severity distribution, status and resolution rates.
- **Dual Database Support:** MySQL for local development and PostgreSQL for cloud deployment.

## Technology Stack

| Component | Technologies |
|---|---|
| Backend | Python, FastAPI, SQLAlchemy |
| Frontend | HTML, CSS, JavaScript, Jinja2 |
| AI/ML | Scikit-learn, TF-IDF, Naive Bayes, Pandas, NumPy |
| Database | MySQL, PostgreSQL, SQLite (testing) |
| Security | JWT, Argon2, Bandit, pip-audit |
| Testing | Pytest, TestClient, Coverage |
| DevOps | Docker, Docker Compose, GitHub Actions |
| Deployment | Render, Neon PostgreSQL |

## System Architecture

```mermaid
flowchart TD
    A[Web Interface] --> B[FastAPI REST API]
    B --> C[Authentication and Authorization]
    C --> D[Incident Management]
    D --> E[Hybrid AI Classification]
    D --> F[Troubleshooting Engine]
    D --> G[Historical Incident Retrieval]
    D --> H[SQLAlchemy ORM]
    H --> I[Local MySQL]
    H --> J[Neon PostgreSQL]
```

## AI Classification

The hybrid classification engine combines rule-based keyword matching with a Multinomial Naive Bayes model trained on TF-IDF text features.

Supported categories:

- Database Error
- Authentication Error
- API Error
- Network Error
- Dependency Error
- Server Error
- Frontend Error
- File Error
- Performance Issue

The system provides classification confidence, decision explanations and troubleshooting recommendations.

The model uses a curated synthetic dataset and is intended for decision support and portfolio demonstration.

## Testing & Engineering

| Metric | Result |
|---|---:|
| Unit Tests | 64 |
| Integration Tests | 60 |
| Total Tests Passed | 124 |
| Coverage Across Selected Modules | 85% |

GitHub Actions automates testing, linting, dependency checks and security analysis.

The application is containerized using Docker and deployed on Render with Neon PostgreSQL.

## Local Setup

### Clone the repository

```bash
git clone https://github.com/KousalyaBanda/ResolveAI.git
cd ResolveAI
```

### Run with Docker

Create `.env.docker` using `.env.docker.example` as a reference and replace the credential placeholders.

```bash
docker compose --env-file .env.docker up -d --build
```

Access the application at http://localhost:8000.

### Run without Docker

Create a Python 3.13 virtual environment, activate it and install dependencies:

```bash
python -m pip install -r requirements-prod.txt
```

Configure `.env` using `.env.example`, create the required database and start the application:

```bash
python -m uvicorn app.main:app --reload
```

For PostgreSQL, configure `DATABASE_URL` instead of the MySQL connection variables.

### Run automated tests

```bash
python -m pip install -r requirements-ci.txt
python -m pytest
```

## Author

**Kousalya Banda**

[GitHub](https://github.com/KousalyaBanda) | [Live Project](https://resolveai-7fzz.onrender.com)
