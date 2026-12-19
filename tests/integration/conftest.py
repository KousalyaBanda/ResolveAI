import os

# Set before importing the FastAPI application
os.environ["TESTING"] = "1"

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app import models
from app.database import Base, get_db
from app.main import app

# ==========================================
# ISOLATED TEST DATABASE
# ==========================================


@pytest.fixture
def db_session():

    engine = create_engine(
        "sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool
    )

    TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

    Base.metadata.create_all(bind=engine)

    db = TestingSessionLocal()

    try:
        yield db

    finally:
        db.close()
        Base.metadata.drop_all(bind=engine)
        engine.dispose()


# ==========================================
# FASTAPI TEST CLIENT
# ==========================================


@pytest.fixture
def client(db_session):

    def override_get_db():
        yield db_session

    app.dependency_overrides[get_db] = override_get_db

    try:
        with TestClient(app) as test_client:
            yield test_client

    finally:
        app.dependency_overrides.pop(get_db, None)


# ==========================================
# REGISTER TEST USER
# ==========================================


@pytest.fixture
def registered_user(client):

    user_data = {
        "name": "Test Developer",
        "email": "developer@example.com",
        "password": "TestPassword@123",
    }

    response = client.post("/auth/register", json=user_data)

    assert response.status_code in (200, 201), response.text

    return user_data


# ==========================================
# DEVELOPER AUTHENTICATION HEADERS
# ==========================================


@pytest.fixture
def auth_headers(client, registered_user):

    response = client.post(
        "/auth/login",
        data={
            "username": registered_user["email"],
            "password": registered_user["password"],
        },
    )

    assert response.status_code == 200, response.text

    token = response.json()["access_token"]

    return {"Authorization": f"Bearer {token}"}


# ==========================================
# SECOND DEVELOPER ACCOUNT
# ==========================================


@pytest.fixture
def second_user_headers(client):

    user_data = {
        "name": "Second Developer",
        "email": "second@example.com",
        "password": "SecondPassword@123",
    }

    response = client.post("/auth/register", json=user_data)

    assert response.status_code in (200, 201)

    response = client.post(
        "/auth/login",
        data={"username": user_data["email"], "password": user_data["password"]},
    )

    assert response.status_code == 200

    token = response.json()["access_token"]

    return {"Authorization": f"Bearer {token}"}


# ==========================================
# ADMIN AUTHENTICATION HEADERS
# ==========================================


@pytest.fixture
def admin_headers(client, db_session):

    user_data = {
        "name": "Test Admin",
        "email": "admin@example.com",
        "password": "AdminPassword@123",
    }

    response = client.post("/auth/register", json=user_data)

    assert response.status_code in (200, 201)

    admin = (
        db_session.query(models.User)
        .filter(models.User.email == user_data["email"])
        .first()
    )

    assert admin is not None

    admin.role = "admin"

    db_session.commit()

    response = client.post(
        "/auth/login",
        data={"username": user_data["email"], "password": user_data["password"]},
    )

    assert response.status_code == 200

    token = response.json()["access_token"]

    return {"Authorization": f"Bearer {token}"}


# ==========================================
# SAMPLE INCIDENT DATA
# ==========================================


@pytest.fixture
def incident_payload():

    return {
        "title": "MySQL database connection failed",
        "description": "Application cannot connect to MySQL",
        "error_log": "OperationalError 1045 Access denied",
        "severity": "High",
    }


# ==========================================
# CREATE TEST INCIDENT
# ==========================================


@pytest.fixture
def created_incident(client, auth_headers, incident_payload):

    response = client.post("/incidents/", json=incident_payload, headers=auth_headers)

    assert response.status_code in (200, 201), response.text

    return response.json()
