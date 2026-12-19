import pytest


@pytest.fixture
def resolved_incident(client, auth_headers, created_incident):

    incident_id = created_incident["id"]

    response = client.patch(
        f"/incidents/{incident_id}", json={"status": "Resolved"}, headers=auth_headers
    )

    assert response.status_code == 200

    return response.json()


def test_historical_search(client, auth_headers, resolved_incident, incident_payload):

    response = client.post(
        "/history/search", json=incident_payload, headers=auth_headers
    )

    assert response.status_code == 200

    data = response.json()

    assert data["total_matches"] >= 1

    first = data["similar_incidents"][0]

    assert first["incident_id"] == (resolved_incident["id"])

    assert first["similarity_score"] == pytest.approx(1.0, abs=0.001)

    assert len(first["solutions"]) > 0


def test_empty_history(client, auth_headers, incident_payload):

    response = client.post(
        "/history/search", json=incident_payload, headers=auth_headers
    )

    assert response.status_code == 200

    assert response.json()["total_matches"] == 0

    assert response.json()["similar_incidents"] == []


def test_open_incident_excluded(
    client, auth_headers, created_incident, incident_payload
):

    response = client.post(
        "/history/search", json=incident_payload, headers=auth_headers
    )

    assert response.status_code == 200

    assert response.json()["total_matches"] == 0


def test_unrelated_history(client, auth_headers, resolved_incident):

    response = client.post(
        "/history/search",
        json={
            "title": "xyzabczz",
            "description": "qwertyzz zxcvbnzz",
            "error_log": "abcdefxyz",
        },
        headers=auth_headers,
    )

    assert response.status_code == 200

    assert response.json()["total_matches"] == 0


def test_self_exclusion(client, auth_headers, resolved_incident):

    incident_id = resolved_incident["id"]

    response = client.get(f"/history/{incident_id}/similar", headers=auth_headers)

    assert response.status_code == 200

    assert response.json()["similar_incidents"] == []


def test_historical_search_ownership(
    client, second_user_headers, resolved_incident, incident_payload
):

    response = client.post(
        "/history/search", json=incident_payload, headers=second_user_headers
    )

    assert response.status_code == 200

    assert response.json()["total_matches"] == 0


def test_admin_historical_search(
    client, admin_headers, resolved_incident, incident_payload
):

    response = client.post(
        "/history/search", json=incident_payload, headers=admin_headers
    )

    assert response.status_code == 200

    ids = [item["incident_id"] for item in response.json()["similar_incidents"]]

    assert resolved_incident["id"] in ids


def test_history_without_token(client, incident_payload):

    response = client.post("/history/search", json=incident_payload)

    assert response.status_code == 401
