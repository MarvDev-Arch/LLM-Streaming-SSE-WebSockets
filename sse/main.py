from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from fastapi.middleware.cors import CORSMiddleware
import asyncio

app = FastAPI(title="LLM Streaming - SSE Project")

# Enable CORS for frontend communication
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {
        "message": "LLM Streaming Project is running successfully!",
        "status": "Day 2 - SSE Implementation"
    }


async def generate_tokens():
    response = "Hello! Welcome to our LLM Streaming project using Server Sent Events."

    for word in response.split():
        yield f"data: {word}\n\n"
        await asyncio.sleep(0.5)


@app.get("/stream")
async def stream_response():
    return StreamingResponse(
        generate_tokens(),
        media_type="text/event-stream"
    )