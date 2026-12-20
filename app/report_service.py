"""Application operations used by the campus assistant."""

from .db import insert_report, search_reports
from .routes import CATEGORIES, REPORT_TYPES, validate_report


def find_reports(item_name="", report_type="", location="", category="", limit=10):
    """Find recent reports using the same filters as the web application."""
    if len(item_name) > 100 or len(location) > 150:
        raise ValueError("Search text exceeds the allowed length.")
    if report_type and report_type not in REPORT_TYPES:
        raise ValueError("Report type must be Lost or Found.")
    if category and category not in CATEGORIES:
        raise ValueError("Unknown category.")
    if not 1 <= limit <= 50:
        raise ValueError("Limit must be between 1 and 50.")
    reports = search_reports(item_name, report_type, location, category)
    return [report_summary(report) for report in reports[:limit]]


def report_summary(report):
    """Return report fields used in the assistant's responses."""
    return {
        "id": report["id"],
        "item_name": report["item_name"],
        "description": report["description"],
        "category": report["category"],
        "location": report["location"],
        "report_type": report["report_type"],
        "created_at": report["created_at"].isoformat(),
    }


def get_report(report_id):
    """Retrieve a report by its identifier."""
    from .db import get_db_connection
    from psycopg2.extras import RealDictCursor

    if report_id < 1:
        raise ValueError("Report ID must be positive.")
    connection = get_db_connection()
    try:
        with connection.cursor(cursor_factory=RealDictCursor) as cursor:
            cursor.execute("SELECT * FROM reports WHERE id = %s", (report_id,))
            report = cursor.fetchone()
            return report_summary(report) if report else None
    finally:
        connection.close()


def create_report(item_name, description, category, location, report_type):
    """Create a text-only report through the application data layer."""
    item_name, description, category, location, report_type = (
        value.strip()
        for value in (item_name, description, category, location, report_type)
    )
    errors = validate_report(report_type, item_name, description, category, location, None)
    if len(description) > 4000:
        errors.append("Description must not exceed 4000 characters.")
    if errors:
        raise ValueError(" ".join(errors))
    report_id = insert_report(item_name, description, category, location, report_type)
    return {"id": report_id, "item_name": item_name, "report_type": report_type}
