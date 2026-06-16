import json
from channels.generic.websocket import AsyncWebsocketConsumer

class ProductionConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.project_id=self.scope["url_route"]["kwargs"]["project_id"]
        self.group_name=f"project_{self.project_id}"
        await self.channel_layer.group_add(self.group_name,self.channel_name)
        await self.accept()
        await self.send_json({"type":"connected","message":"Live AI production channel connected."})
    async def disconnect(self, close_code):
        await self.channel_layer.group_discard(self.group_name,self.channel_name)
    async def production_update(self,event):
        await self.send_json(event["payload"])
    async def send_json(self,payload):
        await self.send(text_data=json.dumps(payload))
