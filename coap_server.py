import asyncio
from aiocoap import *
from aiocoap.resource import Resource, Site

class SensorResource(Resource):
    def __init__(self):
        super().__init__()
        self.received_data = []

    async def render_post(self, request):
        payload = request.payload.decode('utf-8')
        self.received_data.append(payload)
        print(f"CoAP Server received: {payload}")
        return Message(code=CHANGED, payload=b"Data received successfully")

async def main():
    root = Site()
    sensor_resource = SensorResource()
    root.add_resource(['sensor', 'data'], sensor_resource)
    
    print("CoAP Server starting on port 5683...")
    await Context.create_server_context(root, bind=('localhost', 5683))
    print("CoAP Server running! Waiting for data...")
    
    await asyncio.get_event_loop().create_future()

asyncio.run(main())