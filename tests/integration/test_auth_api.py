from app import models


def test_register_user(client):

    response = client.post(
        "/auth/register",
        json={
            "name": "New Developer",
            "email": "new@example.com",
            "password": "Password@123",
        },
    )

    assert response.status_code in (200, 201)

    data = response.json()

    assert data["email"] == "new@example.com"
    assert data["role"] == "developer"
    assert "password" not in data
    assert "password_hash" not in data


def test_duplicate_registration(client, registered_user):

    response = client.post("/auth/register", json=registered_user)

    assert response.status_code in (400, 409)


def test_invalid_email_registration(client):

    response = client.post(
        "/auth/register",
        json={
            "name": "Invalid User",
            "email": "invalid-email",
            "password": "Password@123",
        },
    )

    assert response.status_code == 422


def test_login_success(client, registered_user):

    response = client.post(
        "/auth/login",
        data={
            "username": registered_user["email"],
            "password": registered_user["password"],
        },
    )

    assert response.status_code == 200

    data = response.json()

    assert data["access_token"]
    assert data["token_type"].lower() == "bearer"


def test_invalid_password(client, registered_user):

    response = client.post(
        "/auth/login",
        data={"username": registered_user["email"], "password": "IncorrectPassword"},
    )

    assert response.status_code == 401


def test_unknown_user_login(client):

    response = client.post(
        "/auth/login",
        data={"username": "unknown@example.com", "password": "Password@123"},
    )

    assert response.status_code == 401


def test_current_user_profile(client, auth_headers):

    response = client.get("/auth/me", headers=auth_headers)

    assert response.status_code == 200

    data = response.json()

    assert data["email"] == "developer@example.com"
    assert data["role"] == "developer"
    assert "password_hash" not in data


def test_profile_without_token(client):

    response = client.get("/auth/me")

    assert response.status_code == 401


def test_invalid_token(client):

    response = client.get("/auth/me", headers={"Authorization": "Bearer invalid-token"})

    assert response.status_code == 401


def test_password_stored_securely(registered_user, db_session):

    user = (
        db_session.query(models.User)
        .filter(models.User.email == registered_user["email"])
        .first()
    )

    assert user is not None

    assert user.password_hash != (registered_user["password"])

    assert user.password_hash
