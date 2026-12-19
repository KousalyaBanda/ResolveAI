# ==============================
# INCIDENT CLASSIFICATION RULES
# ==============================

RULES = [
    {
        "category": "Database Error",
        "keywords": [
            "mysql",
            "sqlalchemy",
            "operationalerror",
            "1045",
            "database connection",
            "table doesn't exist",
            "sql syntax",
        ],
        "severity": "High",
        "solution": (
            "Check database credentials, database "
            "availability, connection configuration "
            "and SQL queries."
        ),
    },
    {
        "category": "Authentication Error",
        "keywords": [
            "unauthorized",
            "401",
            "403",
            "invalid token",
            "expired token",
            "jwt",
            "incorrect password",
            "authentication failed",
        ],
        "severity": "Medium",
        "solution": (
            "Verify login credentials, token expiration and user access permissions."
        ),
    },
    {
        "category": "API Error",
        "keywords": [
            "method not allowed",
            "405",
            "404",
            "422",
            "endpoint not found",
            "validation error",
            "invalid request",
        ],
        "severity": "Medium",
        "solution": (
            "Verify the API endpoint, HTTP method, request parameters and request body."
        ),
    },
    {
        "category": "Network Error",
        "keywords": [
            "connection timeout",
            "connection refused",
            "network error",
            "dns failure",
            "connection reset",
            "connectiontimeouterror",
        ],
        "severity": "High",
        "solution": (
            "Check network connectivity, firewall rules, "
            "DNS settings and service availability."
        ),
    },
    {
        "category": "Dependency Error",
        "keywords": [
            "modulenotfounderror",
            "importerror",
            "no module named",
            "package not found",
            "dependency conflict",
        ],
        "severity": "Medium",
        "solution": (
            "Activate the correct virtual environment, "
            "install missing dependencies and verify "
            "package versions."
        ),
    },
    {
        "category": "Server Error",
        "keywords": [
            "internal server error",
            "500",
            "502",
            "503",
            "service unavailable",
            "server crashed",
        ],
        "severity": "High",
        "solution": (
            "Inspect application logs, check server health "
            "and verify dependent services before recovery."
        ),
    },
    {
        "category": "Frontend Error",
        "keywords": [
            "javascript",
            "typeerror",
            "referenceerror",
            "undefined",
            "css",
            "chart is not defined",
        ],
        "severity": "Medium",
        "solution": (
            "Inspect the browser console, verify JavaScript "
            "functions, HTML element IDs and static files."
        ),
    },
    {
        "category": "File Error",
        "keywords": [
            "filenotfounderror",
            "file not found",
            "permission denied",
            "invalid file path",
            "no such file",
        ],
        "severity": "Medium",
        "solution": (
            "Verify file paths, file existence and application access permissions."
        ),
    },
    {
        "category": "Performance Issue",
        "keywords": [
            "slow response",
            "high cpu",
            "memory leak",
            "high memory",
            "performance issue",
            "out of memory",
        ],
        "severity": "High",
        "solution": (
            "Monitor CPU and memory usage, inspect slow "
            "queries and identify resource bottlenecks."
        ),
    },
]
import re


def keyword_exists(keyword, text):
    pattern = r"\b" + re.escape(keyword) + r"\b"
    return re.search(pattern, text) is not None


def analyze_incident(title: str, description: str, error_log: str = ""):
    text = " ".join([title, description, error_log or ""]).lower()

    text = " ".join(text.split())

    best_result = {
        "category": "Unknown",
        "recommended_severity": "Medium",
        "suggestion": (
            "Review the incident details and application "
            "logs to identify the root cause."
        ),
        "matched_keywords": [],
        "match_score": 0,
        "source": "rule_based",
    }

    for rule in RULES:
        matched_keywords = []

        for keyword in rule["keywords"]:
            if keyword_exists(keyword, text):
                matched_keywords.append(keyword)

        score = len(matched_keywords)

        if score > best_result["match_score"]:
            best_result = {
                "category": rule["category"],
                "recommended_severity": rule["severity"],
                "suggestion": rule["solution"],
                "matched_keywords": matched_keywords,
                "match_score": score,
                "source": "rule_based",
            }

    critical_keywords = [
        "data loss",
        "production outage",
        "security breach",
        "database corruption",
        "data breach",
    ]

    for keyword in critical_keywords:
        if keyword_exists(keyword, text):
            best_result["recommended_severity"] = "Critical"
            break

    return best_result
