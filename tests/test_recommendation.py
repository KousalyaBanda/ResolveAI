import pytest

from app.services import recommendation
from app.services.recommendation import (
    find_context_matches,
    generate_recommendations,
    get_escalation_information,
    remove_duplicates,
)

# ==========================================
# CONTROLLED CLASSIFICATION FIXTURE
# ==========================================


@pytest.fixture
def database_classification(monkeypatch):

    def mock_analysis(*args, **kwargs):

        return {
            "category": "Database Error",
            "recommended_severity": "High",
            "source": "hybrid",
        }

    monkeypatch.setattr(recommendation, "hybrid_analyze_incident", mock_analysis)


# ==========================================
# CONTEXT MATCHING
# ==========================================


def test_context_matching():

    matches = find_context_matches(
        "Database Error", "OperationalError 1045 Access denied"
    )

    assert len(matches) > 0

    assert matches[0]["issue"] == ("Database authentication failure")


# ==========================================
# CONTEXT CATEGORY RESTRICTION
# ==========================================


def test_context_category_restriction():

    matches = find_context_matches(
        "Frontend Error", "OperationalError 1045 Access denied"
    )

    assert matches == []


# ==========================================
# ESCALATION PRIORITY
# ==========================================


@pytest.mark.parametrize(
    "severity, priority, escalation",
    [
        ("Critical", "P1", True),
        ("High", "P2", True),
        ("Medium", "P3", False),
        ("Low", "P4", False),
    ],
)
def test_escalation_priority(severity, priority, escalation):

    result = get_escalation_information(severity)

    assert result["priority"] == priority

    assert result["escalation_required"] == escalation


# ==========================================
# REMOVE DUPLICATES
# ==========================================


def test_remove_duplicates():

    result = remove_duplicates(["Step A", "Step B", "Step A"])

    assert result == ["Step A", "Step B"]


# ==========================================
# CONTEXT-AWARE RECOMMENDATIONS
# ==========================================


def test_context_aware_recommendations(database_classification):

    result = generate_recommendations(
        "Database connection failed",
        "Unable to connect to MySQL",
        "OperationalError 1045 Access denied",
        "Medium",
    )

    assert result["category"] == "Database Error"

    assert result["priority"] == "P2"

    assert result["assigned_team"] == "Database Support"

    assert result["recommendation_source"] == ("context_aware")

    assert "Database authentication failure" in (result["detected_issues"])


# ==========================================
# HIGHER USER-SELECTED SEVERITY
# ==========================================


def test_higher_user_severity(database_classification):

    result = generate_recommendations(
        "Database connection failed",
        "Unable to connect to MySQL",
        "1045 Access denied",
        "Critical",
    )

    assert result["effective_severity"] == "Critical"

    assert result["priority"] == "P1"

    assert result["escalation_required"] is True


# ==========================================
# LOWER USER-SELECTED SEVERITY
# ==========================================


def test_lower_user_severity(database_classification):

    result = generate_recommendations(
        "Database connection failed", "Unable to connect to MySQL", "", "Low"
    )

    assert result["effective_severity"] == "High"

    assert result["priority"] == "P2"


# ==========================================
# KNOWLEDGE BASE FALLBACK
# ==========================================


def test_knowledge_base_fallback(database_classification):

    result = generate_recommendations(
        "Database connection issue", "SQLAlchemy session encountered an issue", ""
    )

    assert result["recommendation_source"] == ("knowledge_base")

    assert result["detected_issues"] == []

    assert len(result["troubleshooting_steps"]) > 0


# ==========================================
# INVALID SEVERITY
# ==========================================


def test_invalid_severity(database_classification):

    with pytest.raises(ValueError):
        generate_recommendations(
            "Database connection failed", "Unable to connect to MySQL", "", "Urgent"
        )


# ==========================================
# CRITICAL ESCALATION ACTION
# ==========================================


def test_critical_escalation_action(database_classification):

    result = generate_recommendations(
        "Database connection failed",
        "Unable to connect to MySQL",
        "1045 Access denied",
        "Critical",
    )

    assert result["troubleshooting_steps"][0] == (result["escalation_action"])
