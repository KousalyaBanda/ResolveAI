import pytest

from app.services.classification import analyze_incident

# ==========================================
# CATEGORY CLASSIFICATION TESTS
# ==========================================


@pytest.mark.parametrize(
    "title, description, error_log, expected",
    [
        (
            "Database connection failed",
            "Unable to connect to MySQL",
            "OperationalError 1045",
            "Database Error",
        ),
        (
            "Authentication failed",
            "User cannot access the application",
            "401 Unauthorized expired token",
            "Authentication Error",
        ),
        (
            "API request failed",
            "Incorrect HTTP request",
            "405 Method Not Allowed",
            "API Error",
        ),
        (
            "Network connection failed",
            "Unable to reach remote service",
            "Connection timeout",
            "Network Error",
        ),
        (
            "Python package missing",
            "Application cannot start",
            "ModuleNotFoundError",
            "Dependency Error",
        ),
        (
            "Application server failed",
            "Backend application stopped",
            "500 Internal Server Error",
            "Server Error",
        ),
        (
            "JavaScript function failed",
            "Dashboard button does not work",
            "ReferenceError",
            "Frontend Error",
        ),
        (
            "Required file missing",
            "Application cannot locate file",
            "FileNotFoundError",
            "File Error",
        ),
        (
            "Application performance issue",
            "Application is consuming resources",
            "High CPU memory leak",
            "Performance Issue",
        ),
    ],
)
def test_incident_category(title, description, error_log, expected):

    result = analyze_incident(title, description, error_log)

    assert result["category"] == expected


# ==========================================
# UNKNOWN INCIDENT
# ==========================================


def test_unknown_incident():

    result = analyze_incident("xyzabc", "qwertyzz zxcvbnzz", "")

    assert result["category"] == "Unknown"

    assert result["match_score"] == 0

    assert result["matched_keywords"] == []


# ==========================================
# CRITICAL SEVERITY
# ==========================================


def test_critical_severity():

    result = analyze_incident(
        "Production outage", "MySQL database corruption caused data loss", ""
    )

    assert result["recommended_severity"] == "Critical"


# ==========================================
# CASE INSENSITIVE CLASSIFICATION
# ==========================================


def test_case_insensitive_classification():

    result = analyze_incident(
        "MYSQL CONNECTION FAILED", "DATABASE CONNECTION ERROR", "OPERATIONALERROR"
    )

    assert result["category"] == "Database Error"


# ==========================================
# MATCHED KEYWORDS
# ==========================================


def test_matched_keywords():

    result = analyze_incident(
        "Database connection failed",
        "Unable to connect to MySQL",
        "OperationalError 1045",
    )

    assert "mysql" in result["matched_keywords"]

    assert result["match_score"] > 0


# ==========================================
# RESPONSE STRUCTURE
# ==========================================


def test_classification_response_structure():

    result = analyze_incident("Database error", "MySQL connection failed", "")

    required_keys = {
        "category",
        "recommended_severity",
        "suggestion",
        "matched_keywords",
        "match_score",
        "source",
    }

    assert required_keys.issubset(result.keys())
