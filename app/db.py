
import os

import psycopg2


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
