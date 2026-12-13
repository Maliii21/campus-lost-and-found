
import os

import psycopg2
from psycopg2.extras import RealDictCursor


def get_db_connection():
    """Create a connection to the PostgreSQL database."""

    connection = psycopg2.connect(
        host=os.getenv("DB_HOST", "db"),
        port=int(os.getenv("DB_PORT", "5432")),
        dbname=os.getenv("POSTGRES_DB", "lostfound"),
        user=os.getenv("POSTGRES_USER", "app_user"),
        password=os.environ["POSTGRES_PASSWORD"]
    )

    return connection

def insert_report(
    item_name,
    description,
    category,
    location,
    report_type,
    image_key=None
):
    """Insert a new report into the database."""

    connection = get_db_connection()

    try:
        with connection.cursor() as cursor:

            cursor.execute(
                """
                INSERT INTO reports (
                    item_name,
                    description,
                    category,
                    location,
                    report_type,
                    image_key
                )
                VALUES (%s, %s, %s, %s, %s, %s)
                RETURNING id;
                """,
                (
                    item_name,
                    description,
                    category,
                    location,
                    report_type,
                    image_key
                )
            )

            report_id = cursor.fetchone()[0]

        connection.commit()

        return report_id

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


def search_reports(
    item_name="",
    report_type="",
    location="",
    category=""
):
    """Retrieve reports using optional search filters."""

    query = """
        SELECT
            id,
            item_name,
            description,
            category,
            location,
            report_type,
            image_key,
            created_at
        FROM reports
    """

    conditions = []
    parameters = []

    # Search by item name
    if item_name:
        conditions.append("item_name ILIKE %s")
        parameters.append(f"%{item_name}%")

    # Filter by report type
    if report_type:
        conditions.append("report_type = %s")
        parameters.append(report_type)

    # Search by location
    if location:
        conditions.append("location ILIKE %s")
        parameters.append(f"%{location}%")

    # Filter by category
    if category:
        conditions.append("category = %s")
        parameters.append(category)

    # Combine active search filters
    if conditions:
        query += " WHERE " + " AND ".join(conditions)

    # Display the most recent reports first
    query += " ORDER BY created_at DESC, id DESC;"

    connection = get_db_connection()

    try:
        with connection.cursor(
            cursor_factory=RealDictCursor
        ) as cursor:

            cursor.execute(query, parameters)

            return cursor.fetchall()

    finally:
        connection.close()
