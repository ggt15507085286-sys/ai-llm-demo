from pydantic import BaseModel, Field


class AskIn(BaseModel):
    question: str = Field(..., min_length=1, max_length=2000)
    temperature: float = Field(0.2, ge=0.0, le=1.5)
    max_tokens: int = Field(256, ge=1, le=4096)


class AskOut(BaseModel):
    answer: str
    model: str