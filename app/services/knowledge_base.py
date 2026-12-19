# ==========================================
# RESOLVEAI TROUBLESHOOTING KNOWLEDGE BASE
# ==========================================

KNOWLEDGE_BASE = {
    "Database Error": {
        "possible_causes": [
            "Invalid database credentials",
            "Database service unavailable",
            "Incorrect connection configuration",
            "Invalid SQL query or constraint violation",
            "Database connection pool exhaustion",
        ],
        "troubleshooting_steps": [
            "Verify that the database service is running.",
            "Check database host, port and username.",
            "Verify credentials without exposing passwords.",
            "Test connectivity using an authorized database client.",
            "Inspect database logs and failed SQL queries.",
            "Verify application connectivity after correction.",
        ],
        "preventive_measures": [
            "Monitor database availability.",
            "Configure appropriate connection pooling.",
            "Store database credentials securely.",
            "Maintain regular database backups.",
        ],
        "assigned_team": "Database Support",
    },
    "Authentication Error": {
        "possible_causes": [
            "Invalid login credentials",
            "Expired JWT access token",
            "Invalid token signature",
            "Insufficient user permissions",
        ],
        "troubleshooting_steps": [
            "Verify the authentication endpoint.",
            "Check whether the access token has expired.",
            "Verify the Authorization header format.",
            "Check user roles and access permissions.",
            "Authenticate again and retest the request.",
        ],
        "preventive_measures": [
            "Implement secure token expiration policies.",
            "Monitor repeated authentication failures.",
            "Enforce role-based access control.",
        ],
        "assigned_team": "Security and Authentication",
    },
    "API Error": {
        "possible_causes": [
            "Incorrect API endpoint",
            "Unsupported HTTP method",
            "Invalid request payload",
            "Missing required parameters",
        ],
        "troubleshooting_steps": [
            "Verify the requested endpoint URL.",
            "Check the HTTP request method.",
            "Inspect request headers and payload.",
            "Validate input against the API schema.",
            "Test the endpoint using Swagger or Postman.",
            "Inspect the response status and error message.",
        ],
        "preventive_measures": [
            "Maintain API documentation.",
            "Implement request validation.",
            "Write automated API tests.",
        ],
        "assigned_team": "Backend Development",
    },
    "Network Error": {
        "possible_causes": [
            "Network connectivity failure",
            "DNS resolution failure",
            "Firewall restrictions",
            "Remote service unavailable",
        ],
        "troubleshooting_steps": [
            "Check network connectivity.",
            "Verify the destination hostname.",
            "Check DNS resolution.",
            "Verify the required service port.",
            "Review authorized firewall configurations.",
            "Test connectivity to the remote service.",
        ],
        "preventive_measures": [
            "Monitor network availability.",
            "Configure appropriate request timeouts.",
            "Implement controlled retry mechanisms.",
        ],
        "assigned_team": "Network Operations",
    },
    "Dependency Error": {
        "possible_causes": [
            "Missing Python package",
            "Incompatible package version",
            "Incorrect virtual environment",
            "Dependency version conflict",
        ],
        "troubleshooting_steps": [
            "Verify the active Python environment.",
            "Identify the missing or incompatible package.",
            "Review requirements.txt.",
            "Install approved project dependencies.",
            "Run pip check to identify conflicts.",
            "Retest the application in a controlled environment.",
        ],
        "preventive_measures": [
            "Pin dependency versions.",
            "Use isolated virtual environments.",
            "Test dependency updates before deployment.",
        ],
        "assigned_team": "Development and DevOps",
    },
    "Server Error": {
        "possible_causes": [
            "Unhandled application exception",
            "Backend service failure",
            "Unavailable dependent service",
            "Incorrect deployment configuration",
        ],
        "troubleshooting_steps": [
            "Inspect application server logs.",
            "Check the application health endpoint.",
            "Verify dependent service availability.",
            "Review recent deployment changes.",
            "Follow the approved recovery procedure.",
            "Verify service health after recovery.",
        ],
        "preventive_measures": [
            "Implement centralized logging.",
            "Configure service health monitoring.",
            "Maintain tested deployment rollback procedures.",
        ],
        "assigned_team": "Production Support",
    },
    "Frontend Error": {
        "possible_causes": [
            "Undefined JavaScript function",
            "Incorrect HTML element ID",
            "Missing static resource",
            "Invalid API response handling",
        ],
        "troubleshooting_steps": [
            "Open browser developer tools.",
            "Inspect JavaScript console errors.",
            "Check the Network tab for failed requests.",
            "Verify HTML element IDs and function names.",
            "Check JavaScript and CSS file loading.",
            "Refresh and retest the affected functionality.",
        ],
        "preventive_measures": [
            "Write frontend functionality tests.",
            "Handle API errors gracefully.",
            "Validate JavaScript before deployment.",
        ],
        "assigned_team": "Frontend Development",
    },
    "File Error": {
        "possible_causes": [
            "Missing file",
            "Incorrect file path",
            "Insufficient file permissions",
            "Unavailable storage",
        ],
        "troubleshooting_steps": [
            "Verify that the required file exists.",
            "Check the configured file path.",
            "Verify authorized file access permissions.",
            "Check available storage space.",
            "Restore missing files from trusted sources.",
            "Retest the affected operation.",
        ],
        "preventive_measures": [
            "Validate file paths before processing.",
            "Maintain regular file backups.",
            "Apply appropriate file access permissions.",
        ],
        "assigned_team": "Application Support",
    },
    "Performance Issue": {
        "possible_causes": [
            "High CPU utilization",
            "Excessive memory consumption",
            "Slow database queries",
            "Increased application traffic",
        ],
        "troubleshooting_steps": [
            "Monitor CPU and memory utilization.",
            "Measure application response times.",
            "Identify slow database queries.",
            "Inspect resource-intensive processes.",
            "Investigate recent workload changes.",
            "Test performance after optimization.",
        ],
        "preventive_measures": [
            "Implement resource monitoring.",
            "Optimize database queries.",
            "Perform regular load testing.",
            "Configure resource usage alerts.",
        ],
        "assigned_team": "Performance Engineering",
    },
    "Unknown": {
        "possible_causes": [
            "Insufficient incident information",
            "Unrecognized error pattern",
            "Multiple underlying issues",
        ],
        "troubleshooting_steps": [
            "Collect additional incident details.",
            "Review application and system logs.",
            "Identify the affected component.",
            "Review recent application changes.",
            "Escalate to the appropriate support engineer.",
        ],
        "preventive_measures": [
            "Maintain detailed incident records.",
            "Improve application logging.",
            "Update the troubleshooting knowledge base.",
        ],
        "assigned_team": "General Technical Support",
    },
}


# ==========================================
# RETRIEVE TROUBLESHOOTING INFORMATION
# ==========================================


def get_troubleshooting_guide(category: str):

    return KNOWLEDGE_BASE.get(category, KNOWLEDGE_BASE["Unknown"])
