import traceback
from fastapi import APIRouter
from pydantic import BaseModel
from agents.supervisor_agent import supervisor_graph

router = APIRouter(prefix="/chat", tags=["Chat"])


class ChatRequest(BaseModel):
    query: str
    thread_id: str = "default"


class ChatResponse(BaseModel):
    query: str
    agent_used: str
    response: str


@router.post("/", response_model=ChatResponse)
def chat(request: ChatRequest):
    try:
        result = supervisor_graph.invoke(
            {
                "query": request.query,
                "selected_agent": "",
                "response": ""
            },
            config={"configurable": {"thread_id": request.thread_id}}
        )
        return ChatResponse(
            query=request.query,
            agent_used=result.get("selected_agent", "Unknown"),
            response=result.get("response", "No response generated.")
        )
    except Exception as e:
        print("Chat error:", traceback.format_exc())
        return ChatResponse(
            query=request.query,
            agent_used="error",
            response=f"Sorry, something went wrong: {str(e)}"
        )