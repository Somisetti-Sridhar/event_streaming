import isyncio
from nats.aio.client import client

class NatsBroker:

    def __init__(self, url: str):

        self.url = url
        self.nc = Client()

    async def connect(self):

        await self.nc.connect(self.url)

    async def publish(self, subject: str, data: bytes ):

        await self.nc.publish(subject, data.encode())