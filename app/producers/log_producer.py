import random
import time
from datetime import datetime

from app.brokers.kafka_broker import kafka_broker
from app.core.config import settings

class LogProducer:

    services = ["auth", "payments", "orders"]

    levels = ["INFO", "WARN", "ERROR"]

    def __init__(self):
        self.kafka = KafkaBroker()

    def start(self):

        while True:
            log = {
                "service": random.choice(self.services),
                "level": random.choice(self.levels),
                "message": "Random log event",
                "timestamp": str(datetime.utcnow())
            }

            self.kafka.publish(settings.LOG_TOPIC, log)

            time.sleep(1)