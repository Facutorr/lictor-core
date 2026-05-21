from fastapi import FastAPI
from pydantic import BaseModel
import ollama

app = FastAPI(title="Lictor Core")

class Mensaje(BaseModel):
    texto: str

@app.get("/")
def read_root():
    return {"status": "online", "system": "Lictor Core"}

@app.post("/chat")
def procesar_mensaje(mensaje: Mensaje):
    respuesta = ollama.chat(model='qwen2.5:0.5b', messages=[
        {
            'role': 'user',
            'content': mensaje.texto
        }
    ])
    return {"respuesta": respuesta['message']['content']}