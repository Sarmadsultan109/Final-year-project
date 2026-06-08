import json
from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional
from datetime import datetime

router = APIRouter(prefix="/tickets", tags=["Tickets"])


def load_db():
    with open("database.json", "r") as f:
        return json.load(f)


def save_db(db):
    with open("database.json", "w") as f:
        json.dump(db, f, indent=2)


AGENT_MAP = {
    "Delivery Delay":  "Agent Bilal",
    "Wrong Item":      "Agent Sara",
    "Cancellation":    "Agent Usman",
    "Refund Request":  "Agent Sara",
    "Account Issue":   "Agent Zara",
    "Payment Problem": "Agent Usman",
    "Other":           "Agent Bilal",
}

ALL_AGENTS = ["Agent Bilal", "Agent Sara", "Agent Usman", "Agent Zara"]

def get_least_busy_agent(db):
    counts = {a: 0 for a in ALL_AGENTS}
    for t in db["tickets"]:
        agent = t.get("assigned_agent")
        if agent in counts and t.get("status") != "Resolved":
            counts[agent] += 1
    return min(counts, key=counts.get)

class TicketCreate(BaseModel):
    customer_name: str
    email: str
    issue_type: str
    description: str
    order_id: Optional[str] = None
    assigned_agent: Optional[str] = None


@router.get("/")
def get_all_tickets():
    DB = load_db()
    return {"tickets": DB["tickets"]}


@router.get("/{ticket_id}")
def get_ticket(ticket_id: str):
    DB = load_db()
    for ticket in DB["tickets"]:
        if ticket["ticket_id"].lower() == ticket_id.lower():
            return ticket
    return {"error": f"Ticket {ticket_id} not found."}


@router.delete("/clear")
def clear_all_tickets():
    DB = load_db()
    DB["tickets"] = []
    save_db(DB)
    return {"message": "All tickets cleared successfully"}

@router.post("/")
def create_ticket(ticket: TicketCreate):
    DB = load_db()
    new_id = f"TKT-{5000 + len(DB['tickets']) + 1}"
    new_ticket = {
        "ticket_id": new_id,
        "customer_id": "UNKNOWN",
        "customer_name": ticket.customer_name,
        "email": ticket.email,
        "order_id": ticket.order_id,
        "issue_type": ticket.issue_type,
        "description": ticket.description,
        "status": "Open",
        "priority": "Medium",
        "created_at": datetime.utcnow().isoformat() + "Z",
        "resolved_at": None,
        "assigned_agent": ticket.assigned_agent or get_least_busy_agent(DB)
    }
    DB["tickets"].append(new_ticket)
    save_db(DB)
    return {"message": "Ticket created successfully", "ticket": new_ticket}