# app/main.py

import os
import traceback
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dotenv import load_dotenv

from app.llm_client import LLMClient

# Load environment variables
load_dotenv()

app = FastAPI(title="StoryWeaver API", version="1.0")

# CORS settings (frontend at Vite default port)
origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Debug check
api_key = os.getenv("OPENROUTER_API_KEY")
print("🔑 OPENROUTER_API_KEY loaded:", bool(api_key))

# Initialize LLM client safely
llm_client = None
if api_key:
    llm_client = LLMClient.from_env()
else:
    print("⚠️ No OPENROUTER_API_KEY found! LLM client not initialized.")


# Request body schema
class GenerateRequest(BaseModel):
    prompt: str


@app.post("/generate")
async def generate(request: GenerateRequest):
    try:
        messages = [{"role": "user", "content": request.prompt}]
        text, meta = await llm_client.chat_complete(messages)  # ✅ unpack tuple
        return {"response": text, "meta": meta}  # send string + optional metadata
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))




@app.get("/")
async def root():
    return {"message": "StoryWeaver API is running 🚀"}
