from typing import List
from fastapi import FastAPI
from pydantic import BaseModel
from starlette.responses import Response, JSONResponse

app = FastAPI()


@app.get("/ping")
def health():
    return Response(content="pong", status_code=200, media_type="text/plain")

@app.get("/health")
def health():
    return Response(content="Ok", status_code=200, media_type="text/plain")


class Characteristic(BaseModel):
    ram_memory: int
    rom_memory: int


class Phone(BaseModel):
    identifier: str
    brand: str
    model: str
    characteristics: Characteristic

phones_stored: List[Phone] = []
@app.post("/phones")
def create_phone(phone_payload: List[Phone]):
    phones_stored.extend(phone_payload)
    serialized = serialize_phones()
    return JSONResponse(
        content=serialize_phones(),
        status_code=201,
        media_type="application/json"
    )

def serialize_phones():
    serialized = []
    for p in phones_stored:
        serialized.append(p.model_dump())
    return serialized

@app.get("/phones")
def list_phones():
    return JSONResponse(
        content=serialize_phones(),
        status_code=200,
        media_type="application/json"
    )



@app.get("/phones/{id}")
def get_phone(id: str):
    for phone in phones_stored:
        if phone.identifier == id:
            return JSONResponse(content=serialize_phones(), status_code=200)
    return JSONResponse(
        content={"detail": f"Phone with id {id} not found"},
        status_code=404
    )



@app.put("/phones/{id}/characteristics")
def update_characteristics(id: str, payload: Characteristic):
    for i, phone in enumerate(phones_stored):
        if phone.identifier == id:
            phones_stored[i].characteristics = payload
            return JSONResponse(content=serialize_phones(), status_code=200)
    return JSONResponse(
        content={"detail": f"Phone with id {id} not found"},
        status_code=404
    )



@app.get("/{full_path:path}")
def catch_all(full_path: str):
    return Response(
        content="<html><body><h1>404 NOT FOUND</h1></body></html>",
        status_code=404,
        media_type="text/html"
    )
