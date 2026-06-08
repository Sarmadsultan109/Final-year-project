from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from routers import chat, faq, tickets, orders
import os

app = FastAPI(title="Customer Support AI Agent")

app.add_middleware(CORSMiddleware, allow_origins=["*"],
                   allow_credentials=True, allow_methods=["*"], allow_headers=["*"])

app.include_router(chat.router)
app.include_router(faq.router)
app.include_router(tickets.router)
app.include_router(orders.router)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

@app.get("/", response_class=FileResponse)
def home():
    return FileResponse(os.path.join(BASE_DIR, "index.html"))