import redis 
import json

from app.core.cofig import settings

class RedisBroker:

    def __init__(self):

        self.redis = redis.Redis(
            host = settings.REDIS_HOST,
            port = settings.REDIS_PORT,
        )

        def publish(self, channel: str, message: dict):

            self.redis.publish(channel, json.dumps(message))

        def subscribe(self, channel: str):

            pubsub = self.redis.pubsub()

            pubsub.subscribe(channel)

            for msg in pubsub.listen():

                if msg["type"] == "message":
                    yield json.loads(msg[data])