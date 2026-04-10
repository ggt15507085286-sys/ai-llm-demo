# AI LLM Demo

一个基于 **FastAPI** 构建的最小 LLM 问答服务示例项目。

当前阶段目标是完成一个“可运行、可配置、可演示”的 AI 后端最小闭环，支持通过 **OpenAI 兼容接口** 调用大语言模型，为后续的 Prompt 工程、RAG、请求记录与评估打基础。

---

## 项目功能

当前已实现：

- FastAPI 服务基础骨架
- 健康检查接口 `/health`
- 参数回显接口 `/echo`
- LLM 问答接口 `/ask`
- 使用 `.env` 进行配置管理
- 日志初始化与基础运行日志输出
- 请求/响应模型定义
- LLM 调用逻辑与路由解耦

---

## 技术栈

- Python 3.10+
- FastAPI
- Uvicorn
- Pydantic v2
- Requests
- python-dotenv

---

## 项目结构

```text
ai-llm-demo/
├─ app/
│  ├─ __init__.py
│  ├─ config.py
│  ├─ logging_conf.py
│  ├─ main.py
│  ├─ schemas.py
│  └─ services/
│     ├─ __init__.py
│     └─ llm_service.py
├─ .env
├─ requirements.txt
└─ README.md
```









##
阿里云百炼
https://bailian.console.aliyun.com/cn-beijing?spm=5176.29619931.J__Z58Z6CX7MY__Ll8p1ZOR.1.7dd7521cmX1pAh&tab=model#/model-market