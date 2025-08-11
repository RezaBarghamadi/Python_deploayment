from typing import Union

from fastapi import FastAPI

app = FastAPI()


@app.get("/")
async def read_root():
    return "Kir"

@app.get("/salam")
def salam():
    return "marg salam  khar salam "

@app.get("/salam/{name}")
def name(name):
    return "Salamm khobii " + name 

@app.get("/ahval/{name}/{lname}")
def ahval(name,lname):
    return "hi " + " " + name +" "+ lname

@app.get("/items/{item_id}")
async def read_item(item_id: int, q: Union[str, None] = None):
    return {"item_id": item_id, "q": q}