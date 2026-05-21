from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn

app = FastAPI()

class Message(BaseModel):
    mensaje: str

@app.get("/", tags=["Health Check"])
async def health_check():
    return {"status": "online", "system": "Lictor Core"}

@app.post("/comando", tags=["Comando"])
async def comando(message: Message):
    return {"echo": message.mensaje}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)