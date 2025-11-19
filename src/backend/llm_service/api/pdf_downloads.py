"""
Endpoints para download de PDFs dos relatórios RAG
"""

from fastapi import APIRouter, HTTPException
from fastapi.responses import FileResponse
from starlette.background import BackgroundTask
from datetime import datetime
import os

from clients.rag_client import get_rag_client
from utils.pdf_generator import get_pdf_generator

router = APIRouter(prefix="/api/tools/pdf", tags=["PDF Downloads"])


@router.get("/general/download")
async def download_general_report():
    """
    Download do PDF do relatório geral
    """
    try:
        # Buscar estatísticas via RAG
        rag_client = get_rag_client()
        stats = await rag_client.get_statistics()
        
        # Gerar PDF
        pdf_generator = get_pdf_generator()
        pdf_path = pdf_generator.generate_general_report_pdf(stats)
        
        # Retornar como download
        filename = f"relatorio_geral_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"

        return FileResponse(
            path=pdf_path,
            filename=filename,
            media_type="application/pdf",
            background=BackgroundTask(lambda: os.unlink(pdf_path))
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro gerando PDF: {str(e)}")


@router.get("/individual/download/{call_id}")
async def download_individual_report(call_id: str):
    """
    Download do PDF do relatório individual
    """
    try:
        # Buscar análise específica via RAG
        rag_client = get_rag_client()
        analysis = await rag_client.get_call_analysis(call_id)
        
        if not analysis:
            raise HTTPException(status_code=404, detail=f"Ligação {call_id} não encontrada")
        
        # Gerar PDF
        pdf_generator = get_pdf_generator()
        pdf_path = pdf_generator.generate_individual_report_pdf(analysis)
        
        # Retornar como download
        filename = analysis.get('filename', 'ligacao') or 'ligacao'
        safe_filename = f"relatorio_{filename}_{call_id[:8]}.pdf"

        return FileResponse(
            path=pdf_path,
            filename=safe_filename,
            media_type="application/pdf",
            background=BackgroundTask(lambda: os.unlink(pdf_path))
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro gerando PDF: {str(e)}")