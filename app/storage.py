from pathlib import Path
from uuid import uuid4

from flask import current_app


def upload_image(image):
    """Save an image using temporary local storage."""

    upload_dir = Path(
        current_app.config["LOCAL_UPLOAD_PATH"]
    )

    upload_dir.mkdir(
        parents=True,
        exist_ok=True
    )

    extension = image.filename.rsplit(".", 1)[1].lower()

    filename = f"{uuid4().hex}.{extension}"

    file_path = upload_dir / filename

    try:
        image.save(file_path)

    except Exception:
        file_path.unlink(missing_ok=True)
        raise

    return f"local/{filename}"


def delete_image(image_key):
    """Remove a locally stored image."""

    if not image_key or not image_key.startswith("local/"):
        return

    filename = image_key.removeprefix("local/")

    if not filename or filename != Path(filename).name:
        raise ValueError("Invalid local image key.")

    upload_dir = Path(
        current_app.config["LOCAL_UPLOAD_PATH"]
    )

    file_path = upload_dir / filename

    file_path.unlink(missing_ok=True)