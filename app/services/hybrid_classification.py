import logging

from app.services.classification import RULES, analyze_incident
from ml.predict import predict_incident

logger = logging.getLogger(__name__)


# Experimental ML threshold

ML_CONFIDENCE_THRESHOLD = 0.25


# ==============================
# CATEGORY INFORMATION
# ==============================


def get_category_information(category):

    for rule in RULES:
        if rule["category"] == category:
            return {
                "recommended_severity": rule["severity"],
                "suggestion": rule["solution"],
            }

    return {
        "recommended_severity": "Medium",
        "suggestion": (
            "Review the incident details and "
            "application logs to identify the root cause."
        ),
    }


# ==============================
# HYBRID CLASSIFICATION ENGINE
# ==============================


def hybrid_analyze_incident(title: str, description: str, error_log: str = ""):

    # Step 1: Rule-based analysis

    rule_result = analyze_incident(title, description, error_log)

    # Step 2: Machine learning prediction

    ml_available = True

    try:
        ml_result = predict_incident(title, description, error_log)

    except Exception:
        logger.exception("ML prediction failed. Using rule-based fallback.")

        ml_available = False

        ml_result = {"category": "Unknown", "confidence": 0.0, "probabilities": {}}

    # Step 3: Extract classification results

    rule_category = rule_result["category"]

    ml_category = ml_result["category"]

    ml_confidence = ml_result["confidence"]

    # Step 4: Default to rule-based analysis

    final_category = rule_category

    final_source = "rule_based"

    decision_reason = "Rule-based classification retained."

    # Step 5: Hybrid decision logic

    if not ml_available:
        decision_reason = "ML unavailable. Rule-based fallback used."

    elif rule_category != "Unknown" and rule_category == ml_category:
        final_category = rule_category

        final_source = "hybrid"

        decision_reason = "Both classification engines agree."

    elif rule_category != "Unknown":
        decision_reason = "Known rule matched. Rule-based classification prioritized."

    elif ml_category != "Unknown" and ml_confidence >= ML_CONFIDENCE_THRESHOLD:
        final_category = ml_category

        final_source = "machine_learning"

        decision_reason = "No rule matched. ML probability meets the threshold."

    else:
        final_category = "Unknown"

        decision_reason = "Insufficient classification evidence."

    # Step 6: Retrieve category information

    category_info = get_category_information(final_category)

    # Step 7: Preserve critical severity detection

    recommended_severity = category_info["recommended_severity"]

    if rule_result["recommended_severity"] == "Critical":
        recommended_severity = "Critical"

    # Step 8: Return final analysis

    return {
        "category": final_category,
        "recommended_severity": recommended_severity,
        "suggestion": category_info["suggestion"],
        "matched_keywords": rule_result["matched_keywords"],
        "match_score": rule_result["match_score"],
        "source": final_source,
        "rule_category": rule_category,
        "ml_category": ml_category,
        "ml_confidence": ml_confidence,
        "ml_available": ml_available,
        "decision_reason": decision_reason,
        "probabilities": ml_result["probabilities"],
    }
