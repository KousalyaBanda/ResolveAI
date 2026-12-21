
# ResolveAI

### AI-Powered Production Support & Incident Management System

[![ResolveAI CI](https://github.com/KousalyaBanda/ResolveAI/actions/workflows/ci.yml/badge.svg)](https://github.com/KousalyaBanda/ResolveAI/actions)
![Python](https://img.shields.io/badge/Python-3.13-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688)
![Machine Learning](https://img.shields.io/badge/Machine%20Learning-Scikit--learn-orange)
![Docker](https://img.shields.io/badge/Docker-Containerized-2496ED)
![Tests](https://img.shields.io/badge/Tests-124%20Passed-brightgreen)
![Deployment](https://img.shields.io/badge/Deployment-Render-success)

## Live Demo

- **Application:** https://resolveai-7fzz.onrender.com
- **API Documentation:** https://resolveai-7fzz.onrender.com/docs
- **GitHub Repository:** https://github.com/KousalyaBanda/ResolveAI

> The application is hosted on Render's free tier. The initial request may take 50 seconds or more after inactivity.

## Project Overview

ResolveAI is a full-stack, AI-powered incident management and production support platform designed to help developers and technical support teams identify, classify, troubleshoot and manage software incidents.

The platform combines rule-based intelligence, machine learning, context-aware recommendations and historical incident retrieval to assist users in diagnosing technical issues and improving incident resolution workflows.

Unlike a traditional incident tracking application, ResolveAI provides intelligent decision support throughout the incident lifecycle.

## Problem Statement

Production support teams frequently encounter recurring technical issues involving databases, APIs, authentication, networks, dependencies and application performance.

Manual incident classification and troubleshooting can be time-consuming, inconsistent and dependent on individual technical expertise.

ResolveAI addresses these challenges by providing:

- Automated incident classification
- Context-aware troubleshooting recommendations
- Severity and escalation suggestions
- Historical incident retrieval
- Centralized incident management
- Real-time application analytics

## Key Features

### Intelligent Incident Classification

- Hybrid rule-based and machine learning classification
- TF-IDF text feature extraction
- Multinomial Naive Bayes classifier
- Classification confidence scores
- Category probability distribution
- Explainable classification decisions
- Rule-based fallback when ML predictions are unavailable

### Context-Aware Troubleshooting

- Automated identification of possible causes
- Step-by-step troubleshooting recommendations
- Interactive troubleshooting checklists
- Preventive measures
- Recommended technical support teams
- Severity-based escalation priorities

### Historical Incident Retrieval

- TF-IDF-based text similarity
- Cosine similarity scoring
- Retrieval of previously resolved or closed incidents
- Historical troubleshooting solutions
- User-specific access control

### Incident Management

- Create, view, update and delete incidents
- Incident search and filtering
- Severity and status management
- Automated solution generation
- Incident lifecycle tracking

### Authentication and Security

- User registration and login
- JWT-based authentication
- Argon2 password hashing
- Role-based access control
- Developer and administrator roles
- Protected REST API endpoints
- Environment-based secret management
- User-level incident authorization

### Analytics Dashboard

- Total incident statistics
- Open, resolved and critical incident tracking
- Incident resolution rate
- Severity distribution
- Status distribution
- Daily incident trends
- Interactive data visualization

## Technology Stack

| Layer | Technologies |
|---|---|
| Programming Language | Python 3.13 |
| Backend | FastAPI, Uvicorn |
| Frontend | HTML5, CSS3, JavaScript, Jinja2 |
| ORM | SQLAlchemy |
| Local Database | MySQL |
| Cloud Database | PostgreSQL, Neon |
| Database Drivers | PyMySQL, Psycopg |
| Machine Learning | Scikit-learn, Pandas, NumPy |
| NLP | TF-IDF, Multinomial Naive Bayes |
| Similarity Search | Cosine Similarity |
| Model Persistence | Joblib |
| Authentication | JWT, Argon2 |
| Testing | Pytest, TestClient, Coverage |
| Code Quality | Ruff |
| Security Analysis | Bandit, pip-audit |
| Containerization | Docker, Docker Compose |
| Continuous Integration | GitHub Actions |
| Cloud Deployment | Render |
| Version Control | Git, GitHub |

## System Architecture

```mermaid
flowchart TD
    A[User / Support Engineer] --> B[Web Interface]
    B --> C[FastAPI REST API]
    C --> D[JWT Authentication and Authorization]
    D --> E[Incident Management]
    E --> F[Hybrid Classification Engine]
    F --> G[Rule-Based Classifier]
    F --> H[TF-IDF and Naive Bayes]
    E --> I[Recommendation Engine]
    I --> J[Troubleshooting Knowledge Base]
    E --> K[Historical Incident Retrieval]
    K --> L[Cosine Similarity]
    E --> M[SQLAlchemy ORM]
    C --> N[Analytics Dashboard]
    N --> M
    M --> O[Local MySQL]
    M --> P[Cloud PostgreSQL]
```

## AI and Machine Learning Pipeline

```mermaid
flowchart LR
    A[Incident Title and Description] --> B[Text Preprocessing]
    B --> C[TF-IDF Vectorization]
    C --> D[Naive Bayes Classifier]
    D --> E[Category and Confidence]
    A --> F[Rule-Based Analysis]
    E --> G[Hybrid Decision Engine]
    F --> G
    G --> H[Final Classification]
    H --> I[Troubleshooting Recommendations]
```

### Supported Incident Categories

| Category | Example |
|---|---|
| Database Error | Database connection failure |
| Authentication Error | Invalid or expired JWT |
| API Error | Invalid endpoint or request |
| Network Error | Connection timeout or DNS failure |
| Dependency Error | Missing Python package |
| Server Error | Internal server error |
| Frontend Error | JavaScript runtime error |
| File Error | Missing file or permission issue |
| Performance Issue | High CPU or memory usage |

Incidents that cannot be confidently classified are assigned to an Unknown category for further investigation.

### Machine Learning Approach

The classification model uses a curated synthetic incident dataset covering nine technical incident categories.

The ML pipeline includes:

1. Dataset preparation
2. Text cleaning and normalization
3. TF-IDF feature extraction
4. Stratified training and testing split
5. Multinomial Naive Bayes training
6. Model evaluation
7. Model serialization using Joblib
8. FastAPI integration
9. Hybrid classification with rule-based intelligence

The model is intended for portfolio demonstration and decision support. Its predictions and troubleshooting recommendations should be reviewed by technical personnel before production use.

## Project Structure

```text
ResolveAI/
│
├── app/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── security.py
│   ├── dependencies.py
│   ├── logging_config.py
│   │
│   ├── routers/
│   │   ├── auth.py
│   │   ├── incidents.py
│   │   ├── analysis.py
│   │   ├── analytics.py
│   │   ├── recommendations.py
│   │   ├── history.py
│   │   └── pages.py
│   │
│   └── services/
│       ├── classification.py
│       ├── hybrid_classification.py
│       ├── knowledge_base.py
│       ├── recommendation.py
│       └── historical_retrieval.py
│
├── ml/
│   ├── prepare_dataset.py
│   ├── preprocess.py
│   ├── train_model.py
│   ├── evaluate_model.py
│   ├── save_model.py
│   └── predict.py
│
├── data/
│   └── incidents_dataset.csv
│
├── trained_models/
│   ├── incident_model.joblib
│   └── tfidf_vectorizer.joblib
│
├── templates/
├── static/
│   ├── css/
│   └── js/
│
├── tests/
│   └── integration/
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── Dockerfile
├── compose.yaml
├── .dockerignore
├── .gitignore
├── .env.example
├── .env.docker.example
├── .env.cloud.example
├── requirements.txt
├── requirements-prod.txt
├── requirements-dev.txt
├── requirements-ci.txt
├── pyproject.toml
├── pytest.ini
└── README.md
```

## Database Architecture

ResolveAI supports two relational database engines through SQLAlchemy.

| Environment | Database |
|---|---|
| Local Development | MySQL |
| Docker Development | MySQL |
| Cloud Deployment | PostgreSQL |
| Automated Integration Tests | SQLite |

The application automatically selects PostgreSQL when `DATABASE_URL` is configured. Otherwise, it uses the local MySQL configuration.

### Entity Relationship Diagram

```mermaid
erDiagram
    USERS ||--o{ INCIDENTS : creates
    INCIDENTS ||--o{ SOLUTIONS : contains

    USERS {
        int id PK
        string name
        string email
        string password_hash
        string role
        datetime created_at
    }

    INCIDENTS {
        int id PK
        int user_id FK
        string title
        text description
        text error_log
        string category
        string severity
        string status
        datetime created_at
    }

    SOLUTIONS {
        int id PK
        int incident_id FK
        text suggestion
        string source
        datetime created_at
    }
```

## Getting Started

### Prerequisites

- Python 3.13
- Git
- MySQL or PostgreSQL
- Docker Desktop (optional)

### 1. Clone the Repository

```bash
git clone https://github.com/KousalyaBanda/ResolveAI.git
cd ResolveAI
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Linux/macOS:

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
python -m pip install -r requirements-prod.txt
```

### 4. Configure Environment Variables

Create a `.env` file using `.env.example` as a reference.

For local MySQL development:

```env
DB_HOST=localhost
DB_PORT=3306
DB_USER=your_database_user
DB_PASSWORD=your_database_password
DB_NAME=resolveai
SECRET_KEY=your_secure_random_key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
LOG_LEVEL=INFO
```

Create the MySQL database before starting the application:

```sql
CREATE DATABASE resolveai;
```

For PostgreSQL, configure:

```env
DATABASE_URL=postgresql://username:password@hostname/database?sslmode=require
SECRET_KEY=your_secure_random_key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
LOG_LEVEL=INFO
```

Generate a secure JWT secret:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

Never commit actual environment credentials to GitHub.

### 5. Run the Application

```bash
python -m uvicorn app.main:app --reload
```

Open:

- Application: http://127.0.0.1:8000
- Swagger UI: http://127.0.0.1:8000/docs
- Health Check: http://127.0.0.1:8000/health

## Docker Setup

ResolveAI includes a Docker Compose configuration for running the FastAPI application and MySQL database together.

Create `.env.docker` using `.env.docker.example` as a reference and replace all secret placeholders.

Start the containers:

```bash
docker compose --env-file .env.docker up -d --build
```

Check container status:

```bash
docker compose --env-file .env.docker ps
```

Stop the containers:

```bash
docker compose --env-file .env.docker down
```

The MySQL database uses a persistent Docker volume to retain application data.

## REST API Documentation

ResolveAI provides REST APIs with interactive Swagger documentation.

| Method | Endpoint | Description |
|---|---|---|
| POST | `/auth/register` | Register a user |
| POST | `/auth/login` | Authenticate a user |
| GET | `/auth/me` | Retrieve current user |
| GET | `/incidents/` | List authorized incidents |
| POST | `/incidents/` | Create an incident |
| GET | `/incidents/{id}` | Retrieve incident details |
| PUT | `/incidents/{id}` | Replace incident |
| PATCH | `/incidents/{id}` | Update incident |
| DELETE | `/incidents/{id}` | Delete incident |
| POST | `/analysis/preview` | Preview AI classification |
| POST | `/recommendations/preview` | Generate recommendations |
| POST | `/history/search` | Search similar incidents |
| GET | `/history/{id}/similar` | Retrieve related incidents |
| GET | `/health` | Application health check |
| GET | `/db-check` | Database connectivity check |

Explore the complete API documentation:

https://resolveai-7fzz.onrender.com/docs

## Testing and Quality Assurance

ResolveAI includes automated unit and integration tests covering authentication, authorization, incident management, AI classification, recommendations, historical retrieval and analytics.

| Metric | Result |
|---|---:|
| Unit Tests | 64 |
| Integration Tests | 60 |
| Total Automated Tests Passed | 124 |
| Test Coverage Across Selected Modules | 85% |

### Run Tests

```bash
python -m pip install -r requirements-ci.txt
python -m pytest
```

### Generate Coverage Report

```bash
python -m pytest --cov=app --cov=ml --cov-report=term-missing
```

### Code Quality and Security Checks

```bash
python -m ruff check app ml tests
python -m ruff format --check app ml tests
python -m bandit -r app ml -ll
python -m pip_audit
```

## Continuous Integration

GitHub Actions automates:

- Python environment setup
- Dependency installation
- Dependency compatibility checks
- Code linting and formatting checks
- Static security analysis
- Dependency vulnerability scanning
- Automated unit and integration tests
- Test coverage report generation

This workflow helps maintain code quality and identify regressions during development.

## Cloud Deployment

ResolveAI is deployed using:

- Render for Docker-based application hosting
- Neon for managed PostgreSQL
- HTTPS for public application access
- Environment variables for secure configuration
- GitHub for source-controlled deployment

```mermaid
flowchart TD
    A[Developer] --> B[GitHub Repository]
    B --> C[GitHub Actions CI]
    B --> D[Render Docker Deployment]
    D --> E[FastAPI Application]
    E --> F[Neon PostgreSQL]
    G[Public Users] -->|HTTPS| E
```

## Engineering Highlights

- Modular and maintainable backend architecture
- Hybrid AI decision-making with explainable predictions
- Secure authentication and role-based authorization
- Context-aware incident resolution assistance
- NLP-based historical incident retrieval
- Multi-database compatibility
- Containerized application infrastructure
- Automated software testing and continuous integration
- Public cloud deployment

## Future Enhancements

- Integration with application monitoring platforms
- Automated incident notifications
- Incident assignment and collaboration workflows
- Expanded real-world incident training datasets
- Advanced semantic similarity using text embeddings
- Database schema migrations with Alembic
- Enhanced observability and monitoring

## Author

**Kousalya Banda**

B.Tech in Computer Science and Engineering  
Specialization: Artificial Intelligence and Machine Learning

- GitHub: https://github.com/KousalyaBanda
- Live Project: https://resolveai-7fzz.onrender.com

## Acknowledgements

ResolveAI was developed as an independent portfolio project to demonstrate practical skills in full-stack software engineering, artificial intelligence, machine learning, database management, automated testing, DevOps and cloud deployment.

---

**ResolveAI — Intelligent Incident Management and Production Support**
