import pytest


@pytest.mark.parametrize(
    "method, endpoint",
    [
        ("GET", "/incidents/{id}"),
        ("PATCH", "/incidents/{id}"),
        ("DELETE", "/incidents/{id}"),
        ("GET", "/analysis/{id}/solutions"),
        ("GET", "/recommendations/{id}"),
        ("GET", "/history/{id}/similar"),
    ],
)
def test_other_user_access_denied(
    client, second_user_headers, created_incident, method, endpoint
):

    incident_id = created_incident["id"]

    url = endpoint.format(id=incident_id)

    options = {"headers": second_user_headers}

    if method == "PATCH":
        options["json"] = {"status": "Resolved"}

    response = client.request(method, url, **options)

    assert response.status_code in (403, 404)


def test_developer_incident_list_isolation(
    client, second_user_headers, created_incident
):

    response = client.get("/incidents/", headers=second_user_headers)

    assert response.status_code == 200

    assert response.json() == []


def test_admin_can_access_incident(client, admin_headers, created_incident):

    incident_id = created_incident["id"]

    response = client.get(f"/incidents/{incident_id}", headers=admin_headers)

    assert response.status_code == 200

    assert response.json()["id"] == incident_id


def test_admin_can_update_incident(client, admin_headers, created_incident):

    incident_id = created_incident["id"]

    response = client.patch(
        f"/incidents/{incident_id}", json={"status": "Resolved"}, headers=admin_headers
    )

    assert response.status_code == 200

    assert response.json()["status"] == "Resolved"


def test_developer_cannot_list_users(client, auth_headers):

    response = client.get("/auth/users", headers=auth_headers)

    assert response.status_code == 403


def test_admin_can_list_users(client, admin_headers):

    response = client.get("/auth/users", headers=admin_headers)

    assert response.status_code == 200

    assert isinstance(response.json(), list)


def test_registration_cannot_grant_admin(client, db_session):

    from app import models

    response = client.post(
        "/auth/register",
        json={
            "name": "Test User",
            "email": "role-test@example.com",
            "password": "Password@123",
            "role": "admin",
        },
    )

    # Rejecting the unexpected field is also valid.
    if response.status_code == 422:
        return

    assert response.status_code in (200, 201)

    user = (
        db_session.query(models.User)
        .filter(models.User.email == "role-test@example.com")
        .first()
    )

    assert user is not None
    assert user.role == "developer"
