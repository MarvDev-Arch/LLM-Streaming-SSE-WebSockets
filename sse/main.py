from fastapi import FastAPI
import asyncio

app = FastAPI(title="LLM Streaming Project")


@app.get("/")
def home():
    return {
        "message": "LLM Streaming Project is running successfully!",
        "status": "Day 1 - Environment Setup Completed"
    }


async def generate_tokens():
    response = "Hello! This is a simulated LLM streaming response."

    for token in response.split():
        yield token + " "
        await asyncio.sleep(0.5)


@app.get("/generate")
async def generate():
    tokens = []

    async for token in generate_tokens():
        print(f"Generated token: {token.strip()}")
        tokens.append(token)

    return {
        "response": "".join(tokens),
        "status": "Token generation completed"
    }