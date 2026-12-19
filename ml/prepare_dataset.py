from pathlib import Path

import pandas as pd

# ==============================
# INCIDENT TRAINING DATA
# ==============================

incident_data = {
    "Database Error": [
        "MySQL connection failed due to invalid credentials",
        "OperationalError 1045 access denied for database user",
        "SQL query failed because of invalid syntax",
        "Database table does not exist",
        "Unable to establish SQLAlchemy database session",
        "Database transaction failed during commit",
        "Duplicate primary key error while inserting record",
        "Foreign key constraint violation in database",
        "Database connection pool exhausted",
        "Unable to execute query because database is unavailable",
    ],
    "Authentication Error": [
        "JWT access token has expired",
        "User login failed due to incorrect password",
        "HTTP 401 unauthorized request",
        "Invalid authentication credentials provided",
        "Access denied because user lacks permission",
        "HTTP 403 forbidden resource access",
        "Authentication token signature verification failed",
        "User session expired and login is required",
        "Password verification failed during authentication",
        "Protected endpoint accessed without bearer token",
    ],
    "API Error": [
        "HTTP 405 method not allowed",
        "API endpoint returned 404 not found",
        "Invalid JSON request body received",
        "HTTP 422 request validation failed",
        "Required API request parameter is missing",
        "Incorrect HTTP method used for endpoint",
        "REST API response format is invalid",
        "API route does not exist",
        "Request payload contains invalid data types",
        "API rejected malformed request with status 400",
    ],
    "Network Error": [
        "Connection timeout while accessing remote service",
        "DNS resolution failed for requested hostname",
        "Network connection unexpectedly disconnected",
        "Connection refused by remote host",
        "Unable to reach destination server over network",
        "Firewall blocked outgoing network connection",
        "Socket connection reset by peer",
        "Internet connectivity interrupted during request",
        "Network packet loss detected",
        "Remote host unreachable due to routing failure",
    ],
    "Dependency Error": [
        "ModuleNotFoundError no module named fastapi",
        "ImportError unable to import required package",
        "Python dependency version conflict detected",
        "Required library is not installed",
        "Application cannot find pandas module",
        "Package installation failed due to incompatibility",
        "Virtual environment missing required dependencies",
        "Installed package version is incompatible",
        "Python library missing during application startup",
        "Dependency resolution failed during pip installation",
    ],
    "Server Error": [
        "HTTP 500 internal server error",
        "HTTP 503 service unavailable",
        "Application server crashed unexpectedly",
        "HTTP 502 bad gateway returned by proxy",
        "Backend service failed to start",
        "Server process terminated unexpectedly",
        "Application service unavailable after deployment",
        "Web server failed to handle incoming requests",
        "Backend worker process stopped responding",
        "Server encountered an unhandled exception",
    ],
    "Frontend Error": [
        "JavaScript ReferenceError variable is not defined",
        "Browser console reports undefined property",
        "CSS stylesheet failed to load",
        "Chart.js graph is not rendering",
        "HTML button click event is not working",
        "JavaScript TypeError cannot read properties of null",
        "Dashboard layout broken on mobile screen",
        "DOM element not found by JavaScript",
        "Frontend form fails to display validation message",
        "Browser interface does not update after API response",
    ],
    "File Error": [
        "FileNotFoundError configuration file missing",
        "Permission denied while opening file",
        "Application cannot locate requested document",
        "Invalid file path specified",
        "Unable to write output file to directory",
        "Uploaded file cannot be accessed",
        "File does not exist at specified location",
        "Operating system denied file read access",
        "Unable to create file in target folder",
        "Configuration file could not be opened",
    ],
    "Performance Issue": [
        "Application response time is extremely slow",
        "High CPU usage detected in application process",
        "Memory leak causes increasing resource consumption",
        "Application running out of available memory",
        "Request processing takes longer than expected",
        "Database query execution is unusually slow",
        "Application throughput decreased under heavy load",
        "Excessive memory usage causes performance degradation",
        "System response latency increased significantly",
        "CPU utilization remains high during normal operation",
    ],
}


# ==============================
# CONVERT DATA INTO ROWS
# ==============================

records = []

for category, examples in incident_data.items():
    for text in examples:
        records.append({"text": text, "category": category})


# ==============================
# CREATE DATAFRAME
# ==============================

df = pd.DataFrame(records)

# Remove duplicate records
df = df.drop_duplicates()

# Shuffle the dataset
df = df.sample(frac=1, random_state=42).reset_index(drop=True)


# ==============================
# SAVE DATASET
# ==============================

BASE_DIR = Path(__file__).resolve().parent.parent

data_dir = BASE_DIR / "data"

data_dir.mkdir(exist_ok=True)

file_path = data_dir / "incidents_dataset.csv"

df.to_csv(file_path, index=False)


# ==============================
# DISPLAY DATASET INFORMATION
# ==============================

print("Dataset created successfully!")

print("\nFile location:")
print(file_path)

print("\nDataset shape:")
print(df.shape)

print("\nFirst five records:")
print(df.head())

print("\nCategory distribution:")
print(df["category"].value_counts())

print("\nMissing values:")
print(df.isnull().sum())

print("\nDuplicate records:")
print(df.duplicated().sum())
