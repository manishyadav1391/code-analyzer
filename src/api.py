from fastapi import FastAPI
from pydantic import BaseModel
import asyncio
from fastapi.middleware.cors import CORSMiddleware

from src.core.orchestrator import Orchestrator




app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

orch = Orchestrator()


class CodeRequest(BaseModel):
    code: str


@app.post("/analyze")
async def analyze_code(request: CodeRequest):
    result = await orch.analyze(request.code)
    return result