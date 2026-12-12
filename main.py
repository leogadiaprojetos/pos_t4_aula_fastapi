from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class Numeros(BaseModel):
    numero1: int
    numero2: int


@app.get("/teste")
def hello_world():
    return {"mensagem": "Hello World"}


# Formato 1: números no caminho da URL -> /soma/1/2
@app.post("/soma/{numero1}/{numero2}")
def soma(numero1: int, numero2: int):
    total = numero1 + numero2
    return {"resultado": total}


# Formato 2: números na query -> /soma_formato2?numero1=1&numero2=2
@app.post("/soma_formato2")
def soma_formato2(numero1: int, numero2: int):
    total = numero1 + numero2
    return {"resultado": total}


# Formato 3: números no corpo da requisição, em JSON
@app.post("/soma_formato3")
def soma_formato3(numeros: Numeros):
    total = numeros.numero1 + numeros.numero2
    return {"resultado": total}
