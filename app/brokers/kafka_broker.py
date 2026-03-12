import json
from kafka import KafkaProducer, KafkaConsumer

from app.core.config  import settings

class kafkaBroker:

    def __init__(self):

        self.producer = KafkaProducer(
            bootstap_servers = settings.KAFKA_BROKER,
            value_serializer = lambda v: json.dumps(v).encode('utf-8')
        )

        def publish(self, topic:str, event:LogEvent):

            self.producer.send(topic, event)

        def consumer(self, topic:str):

            consumer = KafkaConsumer(
                topic,
                bootstrap_servers = settings.KAFKA_BROKER,
                value_deserializer = lambda x: json.loads(x.decode('utf-8'))
            )

            for message in consumer:
                yield message.value