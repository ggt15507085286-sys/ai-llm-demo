import logging
from fastapi import FastAPI, HTTPException, Query

from .config import settings
from .logging_conf import setup_logging
from .schemas import AskIn, AskOut
from .services.llm_service import LLMServiceError, ask_llm

# 初始化日志
setup_logging(settings.log_level)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="AI LLM Demo",
    version="0.1.0",
    description="Minimal FastAPI service for LLM applications (Day 03).",
)

@app.on_event("startup")
async def on_startup():
    logger.info("Starting %s ...", settings.app_name)

@app.on_event("shutdown")
async def on_shutdown():
    logger.info("Shutting down %s ...", settings.app_name)

@app.get("/health")
async def health():
    return {"status": "ok", "app": settings.app_name}

@app.get("/echo")
async def echo(text: str = Query(..., min_length=1, max_length=500)):
    return {"echo": text}

@app.get("/")
async def root():
    return {"message": "AI LLM Demo is running"}

@app.post("/ask", response_model=AskOut)
def ask(payload: AskIn):
    try:
        answer = ask_llm(
            question=payload.question,
            temperature=payload.temperature,
            max_tokens=payload.max_tokens,
        )
        return AskOut(answer=answer, model=settings.llm_model)
    except LLMServiceError as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host=settings.host, port=settings.port, reload=True)