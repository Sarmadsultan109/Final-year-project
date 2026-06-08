from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional
import json

router = APIRouter(prefix='/orders', tags=['Orders'])


def load_db():
    with open("database.json", "r") as f:
        return json.load(f)


def save_db(db):
    with open("database.json", "w") as f:
        json.dump(db, f, indent=2)


class StatusUpdate(BaseModel):
    status: str


@router.get("/")
def get_all_orders():
    DB = load_db()
    return {"orders": DB["orders"]}


@router.get("/{order_id}")
def get_order(order_id: str):
    DB = load_db()
    for order in DB["orders"]:
        if order["order_id"].lower() == order_id.lower():
            return order
    return {"error": f"Order {order_id} not found"}


@router.patch("/{order_id}/status")
def update_order_status(order_id: str, body: StatusUpdate):
    DB = load_db()
    valid = ["Processing", "Shipped", "Delivered", "Cancelled"]
    if body.status not in valid:
        return {"error": f"Invalid status. Must be one of {valid}"}
    for order in DB["orders"]:
        if order["order_id"].lower() == order_id.lower():
            order["status"] = body.status
            save_db(DB)
            return {"message": f"{order_id} updated to {body.status}", "order": order}
    return {"error": f"Order {order_id} not found"}