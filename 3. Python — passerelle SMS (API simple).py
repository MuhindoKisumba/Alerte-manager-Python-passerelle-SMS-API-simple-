from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Message(BaseModel):
    alerts: list | None = None

@app.post("/send")
def send_sms(data: Message):

    print("SMS ENVOYE")
    print(data)

    return {
        "status":"sent"
    }