import re

from app.services.hybrid_classification import hybrid_analyze_incident
from app.services.knowledge_base import get_troubleshooting_guide

# ==========================================
# CONTEXT-SPECIFIC TROUBLESHOOTING RULES
# ==========================================

CONTEXT_RULES = [
    {
        "category": "Database Error",
        "keywords": ["1045", "access denied"],
        "issue": "Database authentication failure",
        "cause": "Invalid database credentials or permissions",
        "steps": [
            "Verify the database username and password configuration.",
            "Check the DB_USER and DB_PASSWORD environment variables.",
            "Verify the database user's authorized privileges.",
            "Test the connection using MySQL Workbench.",
        ],
    },
    {
        "category": "Database Error",
        "keywords": ["1064", "sql syntax"],
        "issue": "SQL syntax error",
        "cause": "Incorrect SQL query syntax",
        "steps": [
            "Identify the SQL statement that failed.",
            "Check SQL syntax and reserved keywords.",
            "Verify compatibility with the database version.",
            "Test the corrected query in a safe environment.",
        ],
    },
    {
        "category": "Database Error",
        "keywords": ["1146", "table doesn't exist"],
        "issue": "Missing database table",
        "cause": "Missing table or incorrect database schema",
        "steps": [
            "Verify the selected database.",
            "Execute SHOW TABLES to inspect available tables.",
            "Check table names and ORM model definitions.",
            "Review database migration status.",
        ],
    },
    {
        "category": "Authentication Error",
        "keywords": ["401", "expired token", "unauthorized"],
        "issue": "Authentication failure",
        "cause": "Missing, invalid or expired authentication token",
        "steps": [
            "Verify that the user is authenticated.",
            "Check JWT token expiration.",
            "Verify the Authorization Bearer header.",
            "Authenticate again and retry the request.",
        ],
    },
    {
        "category": "Authentication Error",
        "keywords": ["403", "forbidden"],
        "issue": "Authorization failure",
        "cause": "Insufficient user access permissions",
        "steps": [
            "Verify the authenticated user's role.",
            "Check endpoint authorization requirements.",
            "Review resource ownership restrictions.",
            "Request authorized access if required.",
        ],
    },
    {
        "category": "API Error",
        "keywords": ["404", "endpoint not found"],
        "issue": "API resource not found",
        "cause": "Incorrect endpoint or missing resource",
        "steps": [
            "Verify the requested API URL.",
            "Check the FastAPI router prefix.",
            "Verify that the router is registered.",
            "Check whether the requested resource exists.",
        ],
    },
    {
        "category": "API Error",
        "keywords": ["405", "method not allowed"],
        "issue": "Incorrect HTTP method",
        "cause": "Request method does not match the API route",
        "steps": [
            "Inspect the endpoint in Swagger UI.",
            "Verify the HTTP method used by the client.",
            "Check the FastAPI route decorator.",
            "Retry using the supported HTTP method.",
        ],
    },
    {
        "category": "API Error",
        "keywords": ["422", "validation error"],
        "issue": "Request validation failure",
        "cause": "Request data does not match the API schema",
        "steps": [
            "Inspect the validation error response.",
            "Compare the request body with the Pydantic schema.",
            "Verify required fields and data types.",
            "Correct the payload and retry.",
        ],
    },
    {
        "category": "Network Error",
        "keywords": ["connection timeout", "timed out"],
        "issue": "Network connection timeout",
        "cause": "Remote service is unreachable or responding slowly",
        "steps": [
            "Verify remote service availability.",
            "Check network connectivity.",
            "Review request timeout configuration.",
            "Inspect network latency and service logs.",
        ],
    },
    {
        "category": "Network Error",
        "keywords": ["dns failure", "dns resolution"],
        "issue": "DNS resolution failure",
        "cause": "Hostname cannot be resolved",
        "steps": [
            "Verify the destination hostname.",
            "Check DNS resolution using nslookup.",
            "Review authorized DNS configuration.",
            "Verify connectivity after correction.",
        ],
    },
    {
        "category": "Dependency Error",
        "keywords": ["modulenotfounderror", "no module named"],
        "issue": "Missing Python dependency",
        "cause": "Required package is missing from the active environment",
        "steps": [
            "Verify that the correct virtual environment is active.",
            "Identify the missing Python package.",
            "Check the package in requirements.txt.",
            "Install the approved dependency and retest.",
        ],
    },
    {
        "category": "Server Error",
        "keywords": ["500", "internal server error"],
        "issue": "Internal application failure",
        "cause": "Unhandled backend exception",
        "steps": [
            "Inspect the server traceback.",
            "Identify the failing function or endpoint.",
            "Review database and external service errors.",
            "Test the correction in a controlled environment.",
        ],
    },
    {
        "category": "Server Error",
        "keywords": ["503", "service unavailable"],
        "issue": "Service availability failure",
        "cause": "Application or dependent service unavailable",
        "steps": [
            "Check the application health endpoint.",
            "Verify dependent service availability.",
            "Review server resource utilization.",
            "Follow the approved service recovery procedure.",
        ],
    },
    {
        "category": "Frontend Error",
        "keywords": ["referenceerror", "is not defined"],
        "issue": "Undefined JavaScript reference",
        "cause": "Missing function, variable or incorrect script loading",
        "steps": [
            "Open the browser developer console.",
            "Identify the undefined function or variable.",
            "Verify its declaration and scope.",
            "Check JavaScript file loading and execution order.",
            "Save changes and perform a hard refresh.",
        ],
    },
    {
        "category": "Frontend Error",
        "keywords": ["typeerror", "properties of null"],
        "issue": "JavaScript type or DOM reference error",
        "cause": "Missing HTML element or unexpected value",
        "steps": [
            "Inspect the JavaScript error line.",
            "Verify HTML element IDs.",
            "Check whether the DOM element exists.",
            "Verify object values before accessing properties.",
        ],
    },
    {
        "category": "File Error",
        "keywords": ["filenotfounderror", "file not found"],
        "issue": "Required file missing",
        "cause": "Incorrect file path or unavailable file",
        "steps": [
            "Verify that the required file exists.",
            "Check absolute and relative file paths.",
            "Verify the application's working directory.",
            "Restore the required file from a trusted source.",
        ],
    },
    {
        "category": "File Error",
        "keywords": ["permission denied"],
        "issue": "File access failure",
        "cause": "Insufficient file access permissions",
        "steps": [
            "Identify the file or directory being accessed.",
            "Verify the application's execution identity.",
            "Review authorized file permissions.",
            "Request the required access through approved procedures.",
        ],
    },
    {
        "category": "Performance Issue",
        "keywords": ["memory leak", "out of memory"],
        "issue": "Application memory issue",
        "cause": "Excessive memory allocation or retained objects",
        "steps": [
            "Monitor application memory consumption.",
            "Identify processes with increasing memory usage.",
            "Inspect object allocation and resource cleanup.",
            "Test memory optimizations under controlled load.",
        ],
    },
    {
        "category": "Performance Issue",
        "keywords": ["high cpu", "cpu utilization"],
        "issue": "High CPU utilization",
        "cause": "Resource-intensive application processing",
        "steps": [
            "Identify processes consuming excessive CPU.",
            "Inspect resource-intensive application functions.",
            "Review request volume and background tasks.",
            "Profile and optimize the affected operations.",
        ],
    },
]


# ==========================================
# MATCH CONTEXT-SPECIFIC ERROR PATTERNS
# ==========================================


def find_context_matches(category, text):

    text = " ".join(text.lower().split())

    matches = []

    for rule in CONTEXT_RULES:
        # Match only the detected incident category

        if rule["category"] != category:
            continue

        matched_keywords = []

        for keyword in rule["keywords"]:
            pattern = r"\b" + re.escape(keyword) + r"\b"

            if re.search(pattern, text):
                matched_keywords.append(keyword)

        if matched_keywords:
            matches.append(
                {
                    "issue": rule["issue"],
                    "cause": rule["cause"],
                    "steps": rule["steps"],
                    "matched_keywords": matched_keywords,
                    "match_score": len(matched_keywords),
                }
            )

    # Prioritize rules with more matching keywords

    matches.sort(key=lambda item: item["match_score"], reverse=True)

    return matches


# ==========================================
# SEVERITY-BASED ESCALATION
# ==========================================


def get_escalation_information(severity):

    escalation_rules = {
        "Critical": {
            "priority": "P1",
            "escalation_required": True,
            "action": (
                "Immediately notify the incident response "
                "team and follow the emergency procedure."
            ),
        },
        "High": {
            "priority": "P2",
            "escalation_required": True,
            "action": (
                "Prioritize investigation and notify the responsible support team."
            ),
        },
        "Medium": {
            "priority": "P3",
            "escalation_required": False,
            "action": ("Investigate through the standard incident resolution process."),
        },
        "Low": {
            "priority": "P4",
            "escalation_required": False,
            "action": (
                "Schedule investigation according to normal support priorities."
            ),
        },
    }

    return escalation_rules.get(severity, escalation_rules["Medium"])


# ==========================================
# REMOVE DUPLICATE RECOMMENDATIONS
# ==========================================


def remove_duplicates(items):

    return list(dict.fromkeys(items))


# ==========================================
# CONTEXT-AWARE RECOMMENDATION ENGINE
# ==========================================


def generate_recommendations(
    title: str, description: str, error_log: str = "", severity: str = None
):

    # Step 1: Reuse hybrid classification

    analysis = hybrid_analyze_incident(title, description, error_log)

    category = analysis["category"]

    recommended_severity = analysis["recommended_severity"]

    # Step 2: Determine effective severity

    severity_levels = {"Low": 1, "Medium": 2, "High": 3, "Critical": 4}

    if severity is not None and severity not in severity_levels:
        raise ValueError("Invalid incident severity.")

    effective_severity = recommended_severity

    if severity is not None:
        if severity_levels[severity] > severity_levels[recommended_severity]:
            effective_severity = severity

    # Step 3: Retrieve existing knowledge base

    guide = get_troubleshooting_guide(category)

    # Step 4: Combine incident information

    text = " ".join([title, description, error_log or ""])

    # Step 5: Find context-specific matches

    context_matches = find_context_matches(category, text)

    # Step 6: Prepare specific recommendations

    detected_issues = []

    specific_causes = []

    specific_steps = []

    matched_keywords = []

    for match in context_matches:
        detected_issues.append(match["issue"])

        specific_causes.append(match["cause"])

        specific_steps.extend(match["steps"])

        matched_keywords.extend(match["matched_keywords"])

    # Step 7: Combine specific and general causes

    possible_causes = remove_duplicates(specific_causes + guide["possible_causes"])

    # Step 8: Combine troubleshooting steps

    troubleshooting_steps = remove_duplicates(
        specific_steps + guide["troubleshooting_steps"]
    )

    # Step 9: Retrieve escalation information

    escalation = get_escalation_information(effective_severity)

    # Prioritize escalation for critical incidents

    if effective_severity == "Critical":
        troubleshooting_steps.insert(0, escalation["action"])

    # Step 10: Determine recommendation source

    if context_matches:
        recommendation_source = "context_aware"

    else:
        recommendation_source = "knowledge_base"

    # Step 11: Return complete recommendation

    return {
        "category": category,
        "classification_source": analysis["source"],
        "recommended_severity": recommended_severity,
        "effective_severity": effective_severity,
        "priority": escalation["priority"],
        "assigned_team": guide["assigned_team"],
        "escalation_required": escalation["escalation_required"],
        "escalation_action": escalation["action"],
        "detected_issues": remove_duplicates(detected_issues),
        "matched_context_keywords": remove_duplicates(matched_keywords),
        "possible_causes": possible_causes,
        "troubleshooting_steps": troubleshooting_steps,
        "preventive_measures": list(guide["preventive_measures"]),
        "recommendation_source": recommendation_source,
    }


# ==========================================
# TEST RECOMMENDATION ENGINE
# ==========================================

if __name__ == "__main__":
    import json

    title = input("Enter incident title: ")

    description = input("Enter description: ")

    error_log = input("Enter error log: ")

    severity = input("Enter severity (Low/Medium/High/Critical): ").strip().title()

    result = generate_recommendations(title, description, error_log, severity or None)

    print("\n" + "=" * 50)

    print("RESOLVEAI TROUBLESHOOTING RECOMMENDATIONS")

    print("=" * 50)

    print(json.dumps(result, indent=4))
