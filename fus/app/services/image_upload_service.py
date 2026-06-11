import uuid
from google.cloud import storage

from ..config import GCS_BUCKET_NAME

storage_client = storage.Client(project="cs-poc-b9at1eyakuaf6hvxuscmawi")

ALLOWED_IMAGE_TYPES = {
    "image/jpeg": ".jpg",
    "image/jpg": ".jpg",
    "image/png": ".png",
    "image/heic": ".heic"
}

async def upload_image(file, content_type):

    if content_type not in ALLOWED_IMAGE_TYPES:
        raise ValueError(f"Unsupported image type {content_type}")
    
    extension = ALLOWED_IMAGE_TYPES[content_type]

    file_name = f"{uuid.uuid4()}{extension}"
    bucket = storage_client.bucket(
        GCS_BUCKET_NAME
    )
    blob = bucket.blob(file_name)
    blob.upload_from_file(
        file.file,
        content_type=content_type
    )
    return{
        "filename": file_name,
        "url": blob.public_url,
        "content_type": content_type
    }

    
