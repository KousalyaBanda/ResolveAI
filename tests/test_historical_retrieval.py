from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

from app.services import historical_retrieval
from app.services.historical_retrieval import (
    build_incident_text,
    find_similar_incidents,
)

# ==========================================
# MOCK DATABASE FIXTURE
# ==========================================


@pytest.fixture
def mock_db():

    db = MagicMock()

    db.query.return_value.filter.return_value.order_by.return_value.limit.return_value.all.return_value = [
        SimpleNamespace(suggestion="Verify database credentials.", source="rule_based")
    ]

    return db


# ==========================================
# MOCK USER FIXTURE
# ==========================================


@pytest.fixture
def mock_user():

    return SimpleNamespace(id=1, role="developer")


# ==========================================
# MOCK HISTORICAL INCIDENTS
# ==========================================


@pytest.fixture
def historical_incidents():

    return [
        SimpleNamespace(
            id=1,
            title="MySQL database connection failed",
            description="Unable to connect to MySQL",
            error_log="1045 Access denied",
            category="Database Error",
            severity="High",
            status="Resolved",
        ),
        SimpleNamespace(
            id=2,
            title="JavaScript function missing",
            description="Dashboard button failed",
            error_log="ReferenceError",
            category="Frontend Error",
            severity="Medium",
            status="Resolved",
        ),
        SimpleNamespace(
            id=3,
            title="Database authentication failed",
            description="MySQL credentials are invalid",
            error_log="1045 Access denied",
            category="Database Error",
            severity="High",
            status="Closed",
        ),
    ]


# ==========================================
# TEXT NORMALIZATION
# ==========================================


def test_build_incident_text():

    result = build_incident_text("  MYSQL Error  ", "Connection Failed", None)

    assert result == ("mysql error connection failed")


# ==========================================
# EMPTY HISTORY
# ==========================================


def test_empty_history(monkeypatch, mock_db, mock_user):

    monkeypatch.setattr(
        historical_retrieval, "get_historical_incidents", lambda *args, **kwargs: []
    )

    result = find_similar_incidents(
        mock_db, mock_user, "Database error", "Unable to connect to MySQL"
    )

    assert result == []


# ==========================================
# SIMILAR INCIDENT RETRIEVAL
# ==========================================


def test_similar_incident_retrieval(
    monkeypatch, mock_db, mock_user, historical_incidents
):

    monkeypatch.setattr(
        historical_retrieval,
        "get_historical_incidents",
        lambda *args, **kwargs: historical_incidents,
    )

    result = find_similar_incidents(
        mock_db,
        mock_user,
        "MySQL database connection failed",
        "Unable to connect to MySQL",
        "1045 Access denied",
    )

    assert len(result) > 0

    assert result[0]["incident_id"] == 1

    assert result[0]["category"] == "Database Error"

    assert result[0]["similarity_score"] == pytest.approx(1.0, abs=0.001)


# ==========================================
# SIMILARITY RANKING
# ==========================================


def test_similarity_ranking(monkeypatch, mock_db, mock_user, historical_incidents):

    monkeypatch.setattr(
        historical_retrieval,
        "get_historical_incidents",
        lambda *args, **kwargs: historical_incidents,
    )

    result = find_similar_incidents(
        mock_db,
        mock_user,
        "Database connection failed",
        "MySQL connection issue",
        "1045 Access denied",
    )

    scores = [item["similarity_score"] for item in result]

    assert len(scores) >= 2

    assert scores == sorted(scores, reverse=True)


# ==========================================
# UNRELATED INCIDENT
# ==========================================


def test_unrelated_incident(monkeypatch, mock_db, mock_user, historical_incidents):

    monkeypatch.setattr(
        historical_retrieval,
        "get_historical_incidents",
        lambda *args, **kwargs: historical_incidents,
    )

    result = find_similar_incidents(
        mock_db, mock_user, "xyzabczz", "qwertyzz zxcvbnzz", ""
    )

    assert result == []


# ==========================================
# MAXIMUM RESULTS
# ==========================================


def test_maximum_results(monkeypatch, mock_db, mock_user):

    incidents = [
        SimpleNamespace(
            id=index,
            title="MySQL connection failed",
            description="Database access denied",
            error_log="1045",
            category="Database Error",
            severity="High",
            status="Resolved",
        )
        for index in range(1, 11)
    ]

    monkeypatch.setattr(
        historical_retrieval,
        "get_historical_incidents",
        lambda *args, **kwargs: incidents,
    )

    result = find_similar_incidents(
        mock_db, mock_user, "MySQL connection failed", "Database access denied", "1045"
    )

    assert len(result) == 5


# ==========================================
# SAVED SOLUTION RETRIEVAL
# ==========================================


def test_saved_solution_retrieval(
    monkeypatch, mock_db, mock_user, historical_incidents
):

    monkeypatch.setattr(
        historical_retrieval,
        "get_historical_incidents",
        lambda *args, **kwargs: historical_incidents,
    )

    result = find_similar_incidents(
        mock_db,
        mock_user,
        "MySQL database connection failed",
        "Unable to connect to MySQL",
        "1045 Access denied",
    )

    assert len(result) > 0

    assert result[0]["solutions"][0]["suggestion"] == ("Verify database credentials.")
