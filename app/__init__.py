
import os

from flask import Flask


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

    # Register application routes
    from .routes import main

    app.register_blueprint(main)

    return app
