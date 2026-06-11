import json
import aiomqtt
from ..config import MQTT_HOST, MQTT_IMAGE_TOPIC, MQTT_PORT

from ..utils.logging import get_logger

logger = get_logger()

class MQTTService:
    def __init__(self):
        self.client = None 

    async def connect(self):
        self.client = aiomqtt.Client(
            hostname=MQTT_HOST,
            port=MQTT_PORT
        )
        logger.info(f"Hostname: {MQTT_HOST}, Port: {MQTT_PORT}")

    async def publish(self, topic: str, payload: dict):
        logger.info("Publishing to broker")
        async with self.client:
            await self.client.publish(topic=topic, payload=json.dumps(payload))
        logger.info(f"Published to broker with topic: {topic} and payload: {payload}")
