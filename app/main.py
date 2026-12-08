"""Демонстрационный сервис AEF для конвейера Jenkins: проверка живости и реестр персональных данных."""
import os

from fastapi import FastAPI, HTTPException

from app import registry

VERSION = os.getenv("APP_VERSION", "dev")
ENV = os.getenv("APP_ENV", "local")

registry.validate()
app = FastAPI(title="AEF CI demo", version=VERSION)


@app.get("/health")
def health():
    return {"status": "ok", "env": ENV, "version": VERSION}


@app.get("/api/registry")
def fields():
    return registry.as_dicts()


@app.get("/api/registry/{key}")
def field(key: str):
    for f in registry.as_dicts():
        if f["key"] == key:
            return f
    raise HTTPException(status_code=404, detail="FIELD_NOT_FOUND")
