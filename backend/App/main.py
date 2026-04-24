from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sse_starlette.sse import EventSourceResponse
from .schemas import ChatRequest
from .agent import run_agent
import asyncio

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.post("/chat-stream")
async def chat_stream(req: ChatRequest):

    async def event_generator():

        response = run_agent(req.message)

        yield {"data": response}

    return EventSourceResponse(event_generator())