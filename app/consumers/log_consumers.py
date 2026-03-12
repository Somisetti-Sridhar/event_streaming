from app.brokers.kafka_broker import KafkaBroker 
from app.brokers.redis_broker import RedisBroker 
from app.core.config import settings

class LogConsumer:

    def __init__(self):
        self.kafka = KafkaBroker()
        self.redis = RedisBroker()

    def start(self):
        for event in self.kafka.consume(settings.LOG_TOPIC):
            self.redis.publish("logs", event)