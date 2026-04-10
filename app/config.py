import os
from dataclasses import dataclass
from dotenv import load_dotenv

# 自动加载项目根目录下的 .env（不存在也不会报错）
load_dotenv()

@dataclass
class Settings:
    app_name: str = os.getenv("APP_NAME", "ai-llm-demo")
    log_level: str = os.getenv("LOG_LEVEL", "INFO")
    host: str = os.getenv("HOST", "127.0.0.1")
    port: int = int(os.getenv("PORT", "8000"))
    llm_base_url: str = os.getenv("LLM_BASE_URL", "https://[provider-host]/v1")
    llm_api_key: str = os.getenv("LLM_API_KEY", "")
    llm_model: str = os.getenv("LLM_MODEL", "[your-model-name]")
    llm_timeout: int = int(os.getenv("LLM_TIMEOUT", "30"))

settings = Settings()