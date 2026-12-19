def test_analysis_preview(client, auth_headers, incident_payload):

    response = client.post(
        "/analysis/preview", json=incident_payload, headers=auth_headers
    )

    assert response.status_code == 200

    data = response.json()

    assert data["category"] == "Database Error"

    assert data["recommended_severity"] == "High"

    assert data["source"] in ("hybrid", "rule_based", "machine_learning")

    assert 0 <= data["ml_confidence"] <= 1


def test_analysis_response_structure(client, auth_headers, incident_payload):

    response = client.post(
        "/analysis/preview", json=incident_payload, headers=auth_headers
    )

    assert response.status_code == 200

    required_keys = {
        "category",
        "recommended_severity",
        "suggestion",
        "matched_keywords",
        "match_score",
        "source",
        "rule_category",
        "ml_category",
        "ml_confidence",
        "ml_available",
        "decision_reason",
        "probabilities",
    }

    assert required_keys.issubset(response.json().keys())


def test_critical_incident_analysis(client, auth_headers):

    response = client.post(
        "/analysis/preview",
        json={
            "title": "Production outage",
            "description": "MySQL database corruption caused data loss",
            "error_log": "OperationalError 1045",
        },
        headers=auth_headers,
    )

    assert response.status_code == 200

    assert response.json()["recommended_severity"] == "Critical"


def test_saved_solution_retrieval(client, auth_headers, created_incident):

    incident_id = created_incident["id"]

    response = client.get(f"/analysis/{incident_id}/solutions", headers=auth_headers)

    assert response.status_code == 200

    solutions = response.json()

    assert len(solutions) > 0
    assert solutions[0]["suggestion"]
    assert solutions[0]["source"]


def test_analysis_invalid_input(client, auth_headers):

    response = client.post(
        "/analysis/preview",
        json={"title": "A", "description": "B"},
        headers=auth_headers,
    )

    assert response.status_code == 422


def test_analysis_without_token(client, incident_payload):

    response = client.post("/analysis/preview", json=incident_payload)

    assert response.status_code == 401
