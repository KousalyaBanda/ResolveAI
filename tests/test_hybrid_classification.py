from app.services import hybrid_classification

# ==========================================
# MOCK PREDICTION HELPER
# ==========================================


def mock_prediction(category, confidence):

    return {
        "category": category,
        "confidence": confidence,
        "probabilities": {category: confidence},
    }


# ==========================================
# BOTH ENGINES AGREE
# ==========================================


def test_hybrid_agreement(monkeypatch):

    monkeypatch.setattr(
        hybrid_classification,
        "predict_incident",
        lambda *args, **kwargs: mock_prediction("Database Error", 0.90),
    )

    result = hybrid_classification.hybrid_analyze_incident(
        "Database connection failed",
        "Unable to connect to MySQL",
        "OperationalError 1045",
    )

    assert result["category"] == "Database Error"

    assert result["source"] == "hybrid"

    assert result["ml_available"] is True


# ==========================================
# RULE-BASED PRIORITY
# ==========================================


def test_rule_based_priority(monkeypatch):

    monkeypatch.setattr(
        hybrid_classification,
        "predict_incident",
        lambda *args, **kwargs: mock_prediction("Network Error", 0.95),
    )

    result = hybrid_classification.hybrid_analyze_incident(
        "Database connection failed",
        "Unable to connect to MySQL",
        "OperationalError 1045",
    )

    assert result["category"] == "Database Error"

    assert result["source"] == "rule_based"


# ==========================================
# MACHINE LEARNING FALLBACK
# ==========================================


def test_machine_learning_fallback(monkeypatch):

    monkeypatch.setattr(
        hybrid_classification,
        "predict_incident",
        lambda *args, **kwargs: mock_prediction("API Error", 0.85),
    )

    result = hybrid_classification.hybrid_analyze_incident(
        "xyzabc", "qwertyzz zxcvbnzz", ""
    )

    assert result["category"] == "API Error"

    assert result["source"] == "machine_learning"


# ==========================================
# LOW CONFIDENCE PREDICTION
# ==========================================


def test_low_confidence_prediction(monkeypatch):

    monkeypatch.setattr(
        hybrid_classification,
        "predict_incident",
        lambda *args, **kwargs: mock_prediction("API Error", 0.10),
    )

    result = hybrid_classification.hybrid_analyze_incident(
        "xyzabc", "qwertyzz zxcvbnzz", ""
    )

    assert result["category"] == "Unknown"

    assert result["source"] == "rule_based"


# ==========================================
# MACHINE LEARNING FAILURE
# ==========================================


def test_ml_failure_fallback(monkeypatch):

    def failing_prediction(*args, **kwargs):

        raise RuntimeError("Simulated model failure")

    monkeypatch.setattr(hybrid_classification, "predict_incident", failing_prediction)

    result = hybrid_classification.hybrid_analyze_incident(
        "Database connection failed",
        "Unable to connect to MySQL",
        "OperationalError 1045",
    )

    assert result["category"] == "Database Error"

    assert result["source"] == "rule_based"

    assert result["ml_available"] is False


# ==========================================
# CRITICAL SEVERITY PRESERVATION
# ==========================================


def test_critical_severity_preserved(monkeypatch):

    monkeypatch.setattr(
        hybrid_classification,
        "predict_incident",
        lambda *args, **kwargs: mock_prediction("Database Error", 0.90),
    )

    result = hybrid_classification.hybrid_analyze_incident(
        "Production outage", "MySQL database corruption caused data loss", ""
    )

    assert result["recommended_severity"] == "Critical"
