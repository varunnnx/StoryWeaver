# app/schemas.py
from pydantic import BaseModel, Field
from typing import Optional, List, Any

class StoryPromptRequest(BaseModel):
    premise: str = Field(..., description="Short premise for the story")
    genre: Optional[str] = Field(None, description="Preferred genre (e.g., cyberpunk, fantasy)")
    tone: Optional[str] = Field(None, description="Optional tone (e.g., whimsical, dark, hopeful)")
    target_length: Optional[int] = Field(250, description="Approx words per scene")
    temperature: Optional[float] = Field(0.8, ge=0, le=2)

class ContinueRequest(BaseModel):
    story_so_far: str
    chosen_option: Optional[str] = Field(None, description="The choice the user selected from the last scene")
    notes: Optional[str] = Field(None, description="Optional extra guidance")
    target_length: Optional[int] = Field(250)
    temperature: Optional[float] = Field(0.8, ge=0, le=2)

class Usage(BaseModel):
    prompt_tokens: Optional[int] = None
    completion_tokens: Optional[int] = None
    total_tokens: Optional[int] = None

class StoryResponse(BaseModel):
    text: str
    model: str
    provider: str
    usage: Optional[Usage] = None
    stop_reason: Optional[str] = None

class HealthResponse(BaseModel):
    status: str
    provider: str
    model: str
    ok: bool = True