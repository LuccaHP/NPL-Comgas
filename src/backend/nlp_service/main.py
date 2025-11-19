from fastapi import FastAPI
from api.controllers import audio_controller, call_analysis_controller, webhook_controller
from dotenv import load_dotenv

# Carregar variáveis de ambiente do arquivo .env
load_dotenv()
from api.controllers import qa_controller
import logging
import os

def _configure_logging() -> None:
    level_str = os.getenv("LOG_LEVEL", "INFO").upper()
    level = getattr(logging, level_str, logging.INFO)
    logging.basicConfig(
        level=level,
        format="%(asctime)s %(levelname)s %(name)s %(message)s",
    )


_configure_logging()

app = FastAPI(
    title="API Orquestradora de Análise de Áudio",
    description="Processa arquivos de áudio, orquestra a transcrição, mapeamento de locutor, análise de score e persistência dos resultados.",
    version="2.0.0",
    openapi_tags=[
        {"name": "Processamento de Áudio", "description": "Upload e processamento de arquivos"},
        {"name": "Quality Assurance", "description": "Critérios e análise de QA de transcrições"},
        {"name": "Consultas RAG", "description": "Endpoints para consultas RAG e LLM Agent"},
        {"name": "Webhooks", "description": "Gerenciamento de entrega de webhooks"},
    ],
)

app.include_router(audio_controller.router, prefix="/api")
app.include_router(qa_controller.router, prefix="/api")
app.include_router(call_analysis_controller.router, prefix="/api")
app.include_router(webhook_controller.router, prefix="/api")

@app.get("/", tags=["Root"])
async def read_root():
    return {"message": "Bora Bill!!!!⚡⚡⚡⚡⚡😎😎😎😎"}

@app.get("/health")
async def health():
    return {"status": "ok"}