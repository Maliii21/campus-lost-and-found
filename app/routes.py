
from flask import (
    Blueprint,
    render_template,
    request,
    flash,
    current_app
)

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

        # Database and storage integration will be added later
        flash(
            "Report storage is not available yet. No report was saved.",
            "warning"
        )

    return render_template("report.html")
