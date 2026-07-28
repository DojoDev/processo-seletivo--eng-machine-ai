"""
Configuração de injeção de dependências do FastAPI.

Responsável por construir instâncias concretas de infraestrutura e
injetá-las nos casos de uso por meio do mecanismo Depends() do FastAPI.
Este é o composition root — o único lugar onde todas as camadas
são conectadas entre si.
"""

import sqlite3
from typing import Generator

from fastapi import Depends

from app.core.config import Settings, get_settings
from app.domain.ports.ai_service import AIService
from app.domain.ports.sale_repository import SaleRepository
from app.infrastructure.database.connection import get_db_connection
from app.infrastructure.repositories.sqlite_sale_repository import (
    SQLiteSaleRepository,
)
from app.infrastructure.services.gemini_service import GeminiService
from app.application.use_cases.ask_question import AskQuestionUseCase


def get_connection(
    settings: Settings = Depends(get_settings),
) -> Generator[sqlite3.Connection, None, None]:
    """Fornece uma conexão SQLite somente leitura com escopo da requisição."""
    yield from get_db_connection(settings.DATABASE_PATH)


def get_sale_repository(
    conn: sqlite3.Connection = Depends(get_connection),
) -> SaleRepository:
    """Fornece uma implementação concreta de SaleRepository baseada em SQLite."""
    return SQLiteSaleRepository(conn)


def get_ai_service(
    settings: Settings = Depends(get_settings),
) -> AIService:
    """Fornece uma implementação concreta de AIService baseada no Google Gemini."""
    return GeminiService(
        api_key=settings.GEMINI_API_KEY,
        model=settings.GEMINI_MODEL,
    )


def get_ask_question_use_case(
    repository: SaleRepository = Depends(get_sale_repository),
    ai_service: AIService = Depends(get_ai_service),
) -> AskQuestionUseCase:
    """Fornece o caso de uso AskQuestion com suas dependências injetadas."""
    return AskQuestionUseCase(
        sale_repository=repository,
        ai_service=ai_service,
    )