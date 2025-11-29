# core/consumers.py
import json
from channels.generic.websocket import AsyncWebsocketConsumer

class LiveConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        # Ajoute au groupe
        await self.channel_layer.group_add("nuitdelinfo_live", self.channel_name)
        
        # Accepte la connexion WebSocket
        await self.accept()
        
        # ENVOIE LE MESSAGE QUE TU ATTENDS
        await self.send(text_data=json.dumps({
            "type": "connection",
            "message": "WebSocket connecté ! Tu es en direct pour la Nuit de l'Info 2025 !"
        }))

    async def disconnect(self, close_code):
        await self.channel_layer.group_discard("nuitdelinfo_live", self.channel_name)

    # Réception d'un vote
    async def new_vote(self, event):
        await self.send(text_data=json.dumps({
            "type": "vote",
            "submission_id": event["submission_id"],
            "average": round(event["average"], 2),
            "message": f"Nouvelle moyenne : {event['average']:.2f}/10 !"
        }))

    # Réception d'une nouvelle soumission
    async def new_submission(self, event):
        await self.send(text_data=json.dumps({
            "type": "submission",
            "message": "Nouvelle soumission reçue !"
        }))