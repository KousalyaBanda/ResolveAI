def test_create_incident(client, auth_headers, incident_payload):

    response = client.post("/incidents/", json=incident_payload, headers=auth_headers)

    assert response.status_code in (200, 201)

    data = response.json()

    assert data["title"] == incident_payload["title"]
    assert data["category"] == "Database Error"
    assert data["severity"] == "High"
    assert data["status"] == "Open"
    assert data["id"] > 0


def test_list_incidents(client, auth_headers, created_incident):

    response = client.get("/incidents/", headers=auth_headers)

    assert response.status_code == 200

    incidents = response.json()

    assert len(incidents) == 1

    assert incidents[0]["id"] == (created_incident["id"])


def test_get_incident(client, auth_headers, created_incident):

    incident_id = created_incident["id"]

    response = client.get(f"/incidents/{incident_id}", headers=auth_headers)

    assert response.status_code == 200
    assert response.json()["id"] == incident_id


def test_update_incident_status(client, auth_headers, created_incident):

    incident_id = created_incident["id"]

    response = client.patch(
        f"/incidents/{incident_id}", json={"status": "Resolved"}, headers=auth_headers
    )

    assert response.status_code == 200
    assert response.json()["status"] == "Resolved"


def test_update_incident_severity(client, auth_headers, created_incident):

    incident_id = created_incident["id"]

    response = client.patch(
        f"/incidents/{incident_id}", json={"severity": "Critical"}, headers=auth_headers
    )

    assert response.status_code == 200
    assert response.json()["severity"] == "Critical"


def test_replace_incident(client, auth_headers, created_incident):

    incident_id = created_incident["id"]

    response = client.put(
        f"/incidents/{incident_id}",
        json={
            "title": "Expired JWT token",
            "description": "User cannot access protected API",
            "error_log": "401 Unauthorized expired token",
            "severity": "Medium",
            "status": "In Progress",
        },
        headers=auth_headers,
    )

    assert response.status_code == 200

    data = response.json()

    assert data["category"] == "Authentication Error"
    assert data["status"] == "In Progress"


def test_delete_incident(client, auth_headers, created_incident):

    incident_id = created_incident["id"]

    response = client.delete(f"/incidents/{incident_id}", headers=auth_headers)

    assert response.status_code in (200, 204)

    response = client.get(f"/incidents/{incident_id}", headers=auth_headers)

    assert response.status_code == 404


def test_nonexistent_incident(client, auth_headers):

    response = client.get("/incidents/999999", headers=auth_headers)

    assert response.status_code == 404


def test_invalid_incident_title(client, auth_headers, incident_payload):

    incident_payload["title"] = "A"

    response = client.post("/incidents/", json=incident_payload, headers=auth_headers)

    assert response.status_code == 422


def test_invalid_incident_severity(client, auth_headers, incident_payload):

    incident_payload["severity"] = "Urgent"

    response = client.post("/incidents/", json=incident_payload, headers=auth_headers)

    assert response.status_code == 422


def test_invalid_incident_status(client, auth_headers, created_incident):

    incident_id = created_incident["id"]

    response = client.patch(
        f"/incidents/{incident_id}",
        json={"status": "Invalid Status"},
        headers=auth_headers,
    )

    assert response.status_code == 422


def test_incident_without_authentication(client, incident_payload):

    response = client.post("/incidents/", json=incident_payload)

    assert response.status_code == 401
