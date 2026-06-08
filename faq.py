import json
from fastapi import APIRouter

router = APIRouter(prefix="/faqs", tags=["FAQs"])


def load_db():
    with open("database.json", "r") as f:
        return json.load(f)


@router.get("/")
def get_all_faqs():
    DB = load_db()
    return {"faqs": DB["faqs"]}


@router.get("/{faq_id}")
def get_faq(faq_id: str):
    DB = load_db()
    for faq in DB["faqs"]:
        if faq["faq_id"].lower() == faq_id.lower():
            return faq
    return {"error": f"FAQ {faq_id} not found."}