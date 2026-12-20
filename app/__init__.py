
import os
from pathlib import Path

from flask import Flask, flash, render_template


def create_app():
    """Create and configure the Flask application."""

    app = Flask(__name__)

    # Application configuration
    app.config["SECRET_KEY"] = os.environ["SECRET_KEY"]

    # Image upload configuration
    app.config["MAX_UPLOAD_SIZE_MB"] = int(
        os.getenv("MAX_UPLOAD_SIZE_MB", "5")
    )

    app.config["ALLOWED_IMAGE_EXTENSIONS"] = {
        extension.strip().lower()
        for extension in os.getenv(
            "ALLOWED_IMAGE_EXTENSIONS",
            "jpg,jpeg,png,webp"
        ).split(",")
    }

    # Temporary local image storage configuration
    app.config["LOCAL_UPLOAD_PATH"] = os.getenv(
        "LOCAL_UPLOAD_PATH",
        str(
            Path(app.root_path).parent
            / "local-data"
            / "uploads"
        )
    )

    # AWS S3 configuration
    app.config["AWS_DEFAULT_REGION"] = os.getenv(
        "AWS_DEFAULT_REGION", "us-east-1"
    )
    app.config["S3_BUCKET_NAME"] = os.getenv(
        "S3_BUCKET_NAME", ""
    ).strip()
    app.config["S3_OBJECT_PREFIX"] = (
        os.getenv("S3_OBJECT_PREFIX", "reports/").strip("/")
        + "/"
    )
    app.config["S3_PRESIGNED_URL_EXPIRATION"] = int(
        os.getenv("S3_PRESIGNED_URL_EXPIRATION", "300")
    )

    # Limit the total HTTP request size
    app.config["MAX_CONTENT_LENGTH"] = (
        app.config["MAX_UPLOAD_SIZE_MB"] + 1
    ) * 1024 * 1024

    # Register application routes
    from .routes import main

    app.register_blueprint(main)

    from .assistant_routes import assistant

    app.register_blueprint(assistant)

    # Handle oversized HTTP requests
    @app.errorhandler(413)
    def request_too_large(error):
        flash(
            "The submitted request is too large.",
            "danger"
        )

        return render_template("report.html"), 413

    return app
