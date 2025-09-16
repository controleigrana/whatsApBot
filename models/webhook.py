from pydantic import BaseModel

class WebhookIn(BaseModel):
    mensagem: str
