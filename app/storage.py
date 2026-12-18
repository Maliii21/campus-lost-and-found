from pathlib import Path
from uuid import uuid4

import boto3
from flask import current_app


CONTENT_TYPES = {
    "jpg": "image/jpeg",
    "jpeg": "image/jpeg",
    "png": "image/png",
    "webp": "image/webp",
}


def s3_client():
    return boto3.client(
        "s3",
        region_name=current_app.config["AWS_DEFAULT_REGION"]
    )


def upload_image(image):
    """Store an image in S3 or local storage."""

    extension = image.filename.rsplit(".", 1)[1].lower()
    filename = f"{uuid4().hex}.{extension}"
    bucket = current_app.config["S3_BUCKET_NAME"]

    if bucket:
        prefix = current_app.config["S3_OBJECT_PREFIX"]
        key = f"{prefix}{filename}"

        s3_client().put_object(
            Bucket=bucket,
            Key=key,
            Body=image.stream,
            ContentType=CONTENT_TYPES[extension]
        )

        return key

    upload_dir = Path(current_app.config["LOCAL_UPLOAD_PATH"])
    upload_dir.mkdir(parents=True, exist_ok=True)

    file_path = upload_dir / filename

    try:
        image.save(file_path)
    except Exception:
        file_path.unlink(missing_ok=True)
        raise

    return f"local/{filename}"


def delete_image(image_key):
    """Remove an image when report creation fails."""

    if not image_key:
        return

    if image_key.startswith("local/"):
        filename = image_key.removeprefix("local/")

        if not filename or filename != Path(filename).name:
            raise ValueError("Invalid local image key.")

        upload_dir = Path(current_app.config["LOCAL_UPLOAD_PATH"])
        (upload_dir / filename).unlink(missing_ok=True)
        return

    bucket = current_app.config["S3_BUCKET_NAME"]
    prefix = current_app.config["S3_OBJECT_PREFIX"]

    if bucket and image_key.startswith(prefix):
        client = s3_client()

        metadata = client.head_object(
            Bucket=bucket,
            Key=image_key
        )

        params = {"Bucket": bucket, "Key": image_key}

        if metadata.get("VersionId"):
            params["VersionId"] = metadata["VersionId"]

        client.delete_object(**params)


def get_image_url(image_key):
    """Generate a temporary URL for a private S3 image."""

    bucket = current_app.config["S3_BUCKET_NAME"]
    prefix = current_app.config["S3_OBJECT_PREFIX"]

    if (
        not image_key
        or image_key.startswith("local/")
        or not bucket
        or not image_key.startswith(prefix)
    ):
        return None

    return s3_client().generate_presigned_url(
        "get_object",
        Params={
            "Bucket": bucket,
            "Key": image_key
        },
        ExpiresIn=current_app.config[
            "S3_PRESIGNED_URL_EXPIRATION"
        ]
    )
