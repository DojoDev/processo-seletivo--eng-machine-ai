"""
Handlers de rotas para vendas e consultas.

Define endpoints da API para o desafio de Data Intelligence:
- POST /query — faz uma pergunta de negócio em linguagem natural.
- GET /health — verificação de saúde (health check).

Toda a lógica de negócio é delegada aos casos de uso da aplicação.
"""

import logging

from fastapi import APIRouter, Depends, HTTPException

from app.api.dependencies import get_ask_question_use_case
from app.api.schemas.sale_schema import (
    ErrorResponse,
    HealthResponse,
    QuestionRequest,
    QuestionResponse,
)
from app.application.use_cases.ask_question import AskQuestionUseCase

logger = logging.getLogger(__name__)

router = APIRouter()


@router.get("/health", response_model=HealthResponse)
def health_check():
    """Return a simple health status."""
    return HealthResponse()


@router.post(
    "/query",
    response_model=QuestionResponse,
    responses={400: {"model": ErrorResponse}, 500: {"model": ErrorResponse}},
)
def ask_question(
    body: QuestionRequest,
    use_case: AskQuestionUseCase = Depends(get_ask_question_use_case),
):
    """
    Aceite uma pergunta comercial em linguagem natural, gere SQL por meio de IA,

    execute-o no banco de dados e retorne resultados estruturados
    com um resumo textual.
    """
    try:
        result = use_case.execute(body.question)

        return QuestionResponse(
            question=result.question,
            sql_generated=result.sql_generated,
            columns=result.columns,
            rows=[list(row) for row in result.rows],
            summary=result.summary,
        )

    except ValueError as exc:
        logger.warning("Validation error: %s", exc)
        raise HTTPException(status_code=400, detail=str(exc))

    except Exception as exc:
        logger.exception("Unexpected error processing question")
        raise HTTPException(
            status_code=500,
            detail=f"Erro ao processar a pergunta: {str(exc)}",
        )
