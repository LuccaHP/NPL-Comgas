"""
Database connection layer para NLP Service
Configuração SQLAlchemy para conectar com PostgreSQL e substituir mock Pinecone
"""

from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import QueuePool
import os
from typing import Generator

# URL do PostgreSQL - lê do .env
DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise ValueError(
        "DATABASE_URL não encontrada no .env. "
        "Configure: DATABASE_URL=postgresql://user:password@host:port/dbname"
    )

# Configuração do engine SQLAlchemy
# Usar QueuePool para performance em ambiente produção
engine = create_engine(
    DATABASE_URL,
    poolclass=QueuePool,
    pool_size=5,          # Número de conexões no pool
    max_overflow=10,      # Conexões extras se pool esgotado
    pool_pre_ping=True,   # Verificar conexão antes de usar
    echo=False           # True para debug SQL queries
)

# Session factory
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# Base class para todos os models SQLAlchemy
Base = declarative_base()


def get_db() -> Generator:
    """
    Dependency injection para FastAPI
    Fornece session SQLAlchemy com cleanup automático
    
    Usage:
    @app.get("/endpoint")
    def my_endpoint(db: Session = Depends(get_db)):
        # usar db session aqui
        pass
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def test_connection() -> bool:
    """
    Testa conexão com PostgreSQL
    Usado para health checks e validação
    """
    try:
        from sqlalchemy import text
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
        return True
    except Exception as e:
        print(f"Erro testando conexão PostgreSQL: {e}")
        return False


def create_tables():
    """
    Cria todas as tabelas definidas nos models
    Usado para setup inicial (migrations futuras)
    """
    Base.metadata.create_all(bind=engine)


def drop_tables():
    """
    Remove todas as tabelas (CUIDADO!)
    Apenas para desenvolvimento/testes
    """
    Base.metadata.drop_all(bind=engine)