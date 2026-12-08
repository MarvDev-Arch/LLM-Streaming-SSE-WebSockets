from fastapi import FastAPI, WebSocket, WebSocketDisconnect
import asyncio

app = FastAPI(title="LLM Streaming - WebSocket Project")

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()

    try:
        response = "Hello! Welcome to our LLM Streaming project using WebSockets."

        for word in response.split():
            await websocket.send_text(word + " ")
            await asyncio.sleep(0.5)

    except WebSocketDisconnect:
        print("Client disconnected")

    finally:
        if websocket.client_state.name == "CONNECTED":
            await websocket.close()