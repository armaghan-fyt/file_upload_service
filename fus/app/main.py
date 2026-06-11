from fastapi import (
    FastAPI, UploadFile, File, Request, Form
)
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from .services.image_upload_service import upload_image as upload_image_service
from .services.mqtt_service import MQTTService

from .config import MQTT_IMAGE_TOPIC

import uuid
import datetime

from contextlib import asynccontextmanager

from .utils.logging import get_logger

logger = get_logger()



app = FastAPI(
    title = "File upload service",
    description = "An api service that will be called from device to handle image upload and raising event with MQTT broker",
    version = "1.0.0"
)

origins = [
    "*"
]

app.add_middleware(
    CORSMiddleware,
    allow_credentials = False,
    allow_origins = origins,
    allow_headers = ["*"],
    allow_methods = ["*"],
)

mqtt_service = MQTTService()

@app.exception_handler(ValueError)
async def value_error_exception_handler(request: Request, exc: ValueError):
    return JSONResponse(
        status_code=400,
        content={"detail": str(exc), "error_type": "Value Error"}
    )


@app.get("/", tags=["root"])
async def root():
    logger.info("Check.")
    return {
        "status": "healthy",
        "message": "Welcome to the File upload service"
    }


@app.post("/upload_image", tags=['upload','gcs'])
async def upload_image(
    file: UploadFile = File(...),
    device_id: str = Form(...),
    session_id: str = Form(...)
):
    logger.info("Upload image service called.")
    upload_response = await upload_image_service(file=file, content_type=file.content_type)
    logger.info(f"Image uploaded with response: {upload_response}")

    upload_event = {
        "event": "session_ended",
        "image_id": str(uuid.uuid4()),
        "filename": upload_response["filename"],
        "url": upload_response["url"],
        "uploaded_at": datetime.datetime.now().isoformat(),
        "session_id": session_id,
        "device_id": device_id
    }

    await mqtt_service.connect()
    await mqtt_service.publish(
        MQTT_IMAGE_TOPIC,
        payload=upload_event
    )

    return {
        "status": "Success",
        "event": upload_event
    }



