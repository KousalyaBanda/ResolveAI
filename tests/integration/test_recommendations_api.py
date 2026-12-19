def test_recommendation_preview(client, auth_headers, incident_payload):

    response = client.post(
        "/recommendations/preview", json=incident_payload, headers=auth_headers
    )

    assert response.status_code == 200

    data = response.json()

    assert data["category"] == "Database Error"
    assert data["priority"] == "P2"
    assert data["assigned_team"] == "Database Support"

    assert len(data["possible_causes"]) > 0
    assert len(data["troubleshooting_steps"]) > 0
    assert len(data["preventive_measures"]) > 0


def test_context_aware_recommendation(client, auth_headers, incident_payload):

    response = client.post(
        "/recommendations/preview", json=incident_payload, headers=auth_headers
    )

    assert response.status_code == 200

    data = response.json()

    assert data["recommendation_source"] == ("context_aware")

    assert "Database authentication failure" in (data["detected_issues"])


def test_critical_escalation(client, auth_headers, incident_payload):

    incident_payload["severity"] = "Critical"

    response = client.post(
        "/recommendations/preview", json=incident_payload, headers=auth_headers
    )

    assert response.status_code == 200

    data = response.json()

    assert data["priority"] == "P1"
    assert data["escalation_required"] is True

    assert data["effective_severity"] == "Critical"


def test_existing_incident_recommendations(client, auth_headers, created_incident):

    incident_id = created_incident["id"]

    response = client.get(f"/recommendations/{incident_id}", headers=auth_headers)

    assert response.status_code == 200

    assert response.json()["category"] == ("Database Error")


def test_recommendation_nonexistent_incident(client, auth_headers):

    response = client.get("/recommendations/999999", headers=auth_headers)

    assert response.status_code == 404


def test_recommendation_invalid_severity(client, auth_headers, incident_payload):

    incident_payload["severity"] = "Urgent"

    response = client.post(
        "/recommendations/preview", json=incident_payload, headers=auth_headers
    )

    assert response.status_code == 422


def test_recommendation_without_token(client, incident_payload):

    response = client.post("/recommendations/preview", json=incident_payload)

    assert response.status_code == 401
