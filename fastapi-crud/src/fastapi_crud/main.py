from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session
from fastapi_crud.database import get_db
from fastapi_crud.models import Item
from .schemas import ItemCreate, ItemRead
from .database import Base, engine

Base.metadata.create_all(engine)  # creates the table if it doesn't exist

app = FastAPI(title="CRUD API")
DB = Annotated[Session, Depends(get_db)]


def get_item_or_404(item_id: int, db: Session) -> Item:
    item = db.get(Item, item_id)
    if item is None:
        raise HTTPException(status_code=404, detail="Item not found")
    return item


@app.post("/items", response_model=ItemRead, status_code=201)
def create_item(data: ItemCreate, db: DB):
    item = Item(**data.model_dump())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


@app.get("/items", response_model=list[ItemRead])
def list_items(db: DB, skip: int = 0, limit: int = 100):
    return db.scalars(select(Item).order_by(Item.id).offset(skip).limit(limit)).all()


@app.get("/items/{item_id}", response_model=ItemRead)
def get_item(item_id: int, db: DB):
    return get_item_or_404(item_id, db)


@app.put("/items/{item_id}", response_model=ItemRead)
def update_item(item_id: int, data: ItemCreate, db: DB):
    item = get_item_or_404(item_id, db)
    for key, value in data.model_dump().items():
        setattr(item, key, value)
    db.commit()
    db.refresh(item)
    return item


@app.delete("/items/{item_id}", status_code=204)
def delete_item(item_id: int, db: DB):
    item = get_item_or_404(item_id, db)
    db.delete(item)
    db.commit()