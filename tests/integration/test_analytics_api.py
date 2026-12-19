ANALYTICS_URL = "/analytics/overview"


def test_empty_analytics(client, auth_headers):

    response = client.get(ANALYTICS_URL, headers=auth_headers)

    assert response.status_code == 200

    data = response.json()

    assert data["total_incidents"] == 0
    assert data["open_incidents"] == 0
    assert data["resolved_incidents"] == 0


def test_analytics_after_creation(client, auth_headers, created_incident):

    response = client.get(ANALYTICS_URL, headers=auth_headers)

    assert response.status_code == 200

    data = response.json()

    assert data["total_incidents"] == 1
    assert data["open_incidents"] == 1


def test_analytics_after_resolution(client, auth_headers, created_incident):

    incident_id = created_incident["id"]

    response = client.patch(
        f"/incidents/{incident_id}", json={"status": "Resolved"}, headers=auth_headers
    )

    assert response.status_code == 200

    response = client.get(ANALYTICS_URL, headers=auth_headers)

    assert response.status_code == 200

    data = response.json()

    assert data["resolved_incidents"] == 1
    assert data["open_incidents"] == 0


def test_critical_incident_count(client, auth_headers, incident_payload):

    incident_payload["severity"] = "Critical"

    response = client.post("/incidents/", json=incident_payload, headers=auth_headers)

    assert response.status_code in (200, 201)

    response = client.get(ANALYTICS_URL, headers=auth_headers)

    assert response.status_code == 200

    assert response.json()["critical_incidents"] == 1


def test_analytics_without_token(client):

    response = client.get(ANALYTICS_URL)

    assert response.status_code == 401
