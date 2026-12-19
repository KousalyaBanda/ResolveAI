import pytest

from ml.predict import predict_incident

# ==========================================
# REUSABLE PREDICTION FIXTURE
# ==========================================


@pytest.fixture(scope="module")
def prediction():

    return predict_incident(
        "Database connection failed",
        "Application cannot connect to MySQL",
        "OperationalError 1045 Access denied",
    )


# ==========================================
# PREDICTION RESPONSE STRUCTURE
# ==========================================


def test_prediction_structure(prediction):

    required_keys = {"category", "confidence", "source", "probabilities"}

    assert required_keys.issubset(prediction.keys())


# ==========================================
# VALID CATEGORY
# ==========================================


def test_valid_prediction_category(prediction):

    valid_categories = {
        "Database Error",
        "Authentication Error",
        "API Error",
        "Network Error",
        "Dependency Error",
        "Server Error",
        "Frontend Error",
        "File Error",
        "Performance Issue",
        "Unknown",
    }

    assert prediction["category"] in valid_categories


# ==========================================
# CONFIDENCE RANGE
# ==========================================


def test_confidence_range(prediction):

    assert 0 <= prediction["confidence"] <= 1


# ==========================================
# PROBABILITY DISTRIBUTION
# ==========================================


def test_probability_distribution(prediction):

    probabilities = prediction["probabilities"]

    assert len(probabilities) > 0

    assert all(0 <= probability <= 1 for probability in probabilities.values())

    assert sum(probabilities.values()) == pytest.approx(1.0, abs=0.002)


# ==========================================
# UNKNOWN VOCABULARY
# ==========================================


def test_unknown_vocabulary():

    result = predict_incident("xyzabczz", "qwertyzz zxcvbnzz", "abcdefxyz")

    assert result["category"] == "Unknown"

    assert result["confidence"] == 0


# ==========================================
# PREDICTION SOURCE
# ==========================================


def test_prediction_source(prediction):

    assert prediction["source"] == "machine_learning"
