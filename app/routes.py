
from flask import (
    Blueprint,
    render_template,
    request,
    flash,
    current_app,
    redirect,
    url_for
)

from .db import insert_report, search_reports
from .storage import upload_image, delete_image, get_image_url

main = Blueprint("main", __name__)


# Allowed report types
REPORT_TYPES = {"Lost", "Found"}

# Allowed item categories
CATEGORIES = {
    "Electronics",
    "Bags",
    "Books & Stationery",
    "Keys",
    "ID Cards",
    "Clothing",
    "Other"
}


def validate_report(
    report_type,
    item_name,
    description,
    category,
    location,
    image
):
    """Validate submitted report data."""

    errors = []

    # Validate report type
    if report_type not in REPORT_TYPES:
        errors.append("Please select a valid report type.")

    # Validate item name
    if not item_name:
        errors.append("Item name is required.")
    elif len(item_name) > 100:
        errors.append(
            "Item name must not exceed 100 characters."
        )

    # Validate description
    if not description:
        errors.append("Description is required.")

    # Validate category
    if category not in CATEGORIES:
        errors.append("Please select a valid category.")

    # Validate location
    if not location:
        errors.append("Location is required.")
    elif len(location) > 150:
        errors.append(
            "Location must not exceed 150 characters."
        )

    # Validate optional image
    if image and image.filename:

        allowed_extensions = current_app.config[
            "ALLOWED_IMAGE_EXTENSIONS"
        ]

        max_size_mb = current_app.config[
            "MAX_UPLOAD_SIZE_MB"
        ]

        # Validate file extension
        filename = image.filename

        if (
            "." not in filename
            or filename.rsplit(".", 1)[1].lower()
            not in allowed_extensions
        ):
            errors.append("Unsupported image file extension.")

        # Validate file size
        image.stream.seek(0, 2)
        image_size = image.stream.tell()
        image.stream.seek(0)

        max_size_bytes = max_size_mb * 1024 * 1024

        if image_size == 0:
            errors.append("The uploaded image is empty.")

        elif image_size > max_size_bytes:
            errors.append(
                f"Image size must not exceed {max_size_mb} MB."
            )

    return errors


@main.route("/", methods=["GET"])
def home():
    """Display the home page."""

    return render_template("index.html")


@main.route("/report", methods=["GET", "POST"])
def report():
    """Display the reporting form and process submitted data."""

    if request.method == "POST":

        # Receive report data
        report_type = request.form.get("report_type", "").strip()
        item_name = request.form.get("item_name", "").strip()
        description = request.form.get("description", "").strip()
        category = request.form.get("category", "").strip()
        location = request.form.get("location", "").strip()

        # Receive optional image
        image = request.files.get("image")

        # Validate submitted data
        errors = validate_report(
            report_type,
            item_name,
            description,
            category,
            location,
            image
        )

        # Display validation errors
        if errors:
            for error in errors:
                flash(error, "danger")

            return render_template("report.html"), 400


        # Store the optional image
        image_key = None

        if image and image.filename:
            try:
                image_key = upload_image(image)

            except Exception:
                current_app.logger.exception(
                    "Failed to store the uploaded image."
                )

                flash(
                    "Unable to save the image. Please try again.",
                    "danger"
                )

                return render_template("report.html"), 500

        # Save report to PostgreSQL
        try:
            report_id = insert_report(
                item_name=item_name,
                description=description,
                category=category,
                location=location,
                report_type=report_type,
                image_key=image_key
            )

        except Exception:
            current_app.logger.exception(
                "Failed to save report to PostgreSQL."
            )

            # Attempt to remove the image if database insertion fails
            if image_key:
                try:
                    delete_image(image_key)

                except Exception:
                    current_app.logger.exception(
                        "Failed to remove the temporary image."
                    )

            flash(
                "Unable to save the report. Please try again.",
                "danger"
            )

            return render_template("report.html"), 500

        # Display success message
        flash(
            f"Report submitted successfully. Report ID: {report_id}",
            "success"
        )

        return redirect(url_for("main.report"))


    return render_template("report.html")

@main.route("/search", methods=["GET"])
def search():
    """Retrieve and display matching item reports."""

    # Receive optional search filters
    item_name = request.args.get("item_name", "").strip()
    report_type = request.args.get("report_type", "").strip()
    location = request.args.get("location", "").strip()
    category = request.args.get("category", "").strip()

    filters = {
        "item_name": item_name,
        "report_type": report_type,
        "location": location,
        "category": category
    }

    # Validate search filters
    errors = []

    if len(item_name) > 100:
        errors.append(
            "Item name must not exceed 100 characters."
        )

    if report_type and report_type not in REPORT_TYPES:
        errors.append("Please select a valid report type.")

    if len(location) > 150:
        errors.append(
            "Location must not exceed 150 characters."
        )

    if category and category not in CATEGORIES:
        errors.append("Please select a valid category.")

    if errors:
        for error in errors:
            flash(error, "danger")

        return render_template(
            "search.html",
            reports=[],
            filters=filters,
            search_failed=True
        ), 400

    # Retrieve matching reports
    try:
        reports = search_reports(**filters)

    except Exception:
        current_app.logger.exception(
            "Failed to retrieve reports from PostgreSQL."
        )

        flash(
            "Unable to retrieve reports. Please try again.",
            "danger"
        )

        return render_template(
            "search.html",
            reports=[],
            filters=filters,
            search_failed=True
        ), 500

    image_urls = {}

    for item in reports:
        try:
            image_urls[item["id"]] = get_image_url(
                item["image_key"]
            )
        except Exception:
            current_app.logger.warning(
                "Unable to generate image URL."
            )
            image_urls[item["id"]] = None

    return render_template(
        "search.html",
        image_urls=image_urls,
        reports=reports,
        filters=filters,
        search_failed=False
    )
