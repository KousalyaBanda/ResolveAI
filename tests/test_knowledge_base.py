import pytest

from app.services.knowledge_base import KNOWLEDGE_BASE, get_troubleshooting_guide

# ==========================================
# KNOWLEDGE BASE CATEGORIES
# ==========================================


@pytest.mark.parametrize(
    "category",
    [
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
    ],
)
def test_knowledge_base_categories(category):

    assert category in KNOWLEDGE_BASE

    guide = get_troubleshooting_guide(category)

    assert len(guide["possible_causes"]) > 0

    assert len(guide["troubleshooting_steps"]) > 0

    assert len(guide["preventive_measures"]) > 0

    assert guide["assigned_team"]


# ==========================================
# UNKNOWN CATEGORY FALLBACK
# ==========================================


def test_unknown_category_fallback():

    result = get_troubleshooting_guide("Invalid Category")

    expected = get_troubleshooting_guide("Unknown")

    assert result == expected


# ==========================================
# DATABASE SUPPORT TEAM
# ==========================================


def test_database_support_team():

    guide = get_troubleshooting_guide("Database Error")

    assert guide["assigned_team"] == "Database Support"


# ==========================================
# RESPONSE STRUCTURE
# ==========================================


def test_knowledge_base_structure():

    guide = get_troubleshooting_guide("Database Error")

    required_keys = {
        "possible_causes",
        "troubleshooting_steps",
        "preventive_measures",
        "assigned_team",
    }

    assert required_keys.issubset(guide.keys())
