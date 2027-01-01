import os
import uvicorn
from fastapi import FastAPI, Request
from fastapi.responses import FileResponse, JSONResponse
from langchain_core.messages import HumanMessage, ToolMessage
from langgraph.types import Command
from pydantic import BaseModel
from core.agent import app as agent_app

BASE = os.path.dirname(os.path.abspath(__file__))
CONFIG = {"configurable": {"thread_id": "jarvis-web"}}
PORT = 8000
ALLOWED_ORIGINS = {f"http://127.0.0.1:{PORT}", f"http://localhost:{PORT}"}

api = FastAPI()
pending = False  # True while the agent is waiting for a yes/no


@api.middleware("http")
async def only_my_own_page(request: Request, call_next):
    # Stops other websites from sending commands to Jarvis through the browser.
    origin = request.headers.get("origin")
    if origin and origin not in ALLOWED_ORIGINS:
        return JSONResponse({"type": "error", "text": "Blocked origin."}, status_code=403)
    return await call_next(request)


class ChatIn(BaseModel):
    text: str


class ApproveIn(BaseModel):
    answer: str


def pack(result):
    global pending
    if result.get("__interrupt__"):
        pending = True
        return {"type": "approval", "question": result["__interrupt__"][0].value}

    pending = False
    msgs = result["messages"]
    last_human = max(
        (i for i, m in enumerate(msgs) if isinstance(m, HumanMessage)), default=0
    )
    tools = [
        m.name for m in msgs[last_human:] if isinstance(m, ToolMessage) and m.name
    ]
    return {"type": "reply", "text": msgs[-1].content, "tools": tools}


def cancel_pending():
    global pending
    if pending:
        agent_app.invoke(Command(resume="no"), CONFIG)
        pending = False


@api.get("/")
def index():
    return FileResponse(os.path.join(BASE, "index.html"))


@api.post("/api/chat")
def chat(body: ChatIn):
    text = body.text.strip()
    if not text:
        return {"type": "reply", "text": "", "tools": []}
    try:
        cancel_pending()  # a new request means the old question is dropped
        result = agent_app.invoke({"messages": [HumanMessage(content=text)]}, CONFIG)
        return pack(result)
    except Exception as e:
        return {"type": "error", "text": str(e)}


@api.post("/api/approve")
def approve(body: ApproveIn):
    answer = body.answer.lower()
    reply = "yes" if any(w in answer for w in ["yes", "yeah", "confirm"]) else "no"
    try:
        result = agent_app.invoke(Command(resume=reply), CONFIG)
        return pack(result)
    except Exception as e:
        return {"type": "error", "text": str(e)}


@api.post("/api/stop")
def stop():
    try:
        cancel_pending()
    except Exception:
        pass
    return {"type": "reply", "text": "", "tools": []}
@api.get('/health')
def health():
    try:
        return {
            'status':'alive'
        },200
    except Exception as e:
        return str(e)


if __name__ == "__main__":
    print(f"Jarvis UI: http://127.0.0.1:{PORT}")
    uvicorn.run(api, host="127.0.0.1", port=PORT)