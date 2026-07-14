from fastapi import FastAPI

from . import store
from .models import Marketplace

# build variant 2
app = FastAPI(title="Marketplace service", version="0.1.2")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/marketplaces")
def search(name: str = ""):
    return store.find_by_name(name)


@app.post("/marketplaces")
def create(item: Marketplace):
    store.add(item.name)
    return item
