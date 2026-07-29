"""
Esquemas de solicitação e resposta para a API de consulta.

Define modelos Pydantic para serialização/desserialização de dados na
fronteira da API. Trata-se de DTOs da camada de API — não de entidades de domínio.
"""

from pydantic import BaseModel, Field


class QuestionRequest(BaseModel):
    """Corpo da requisição para o endpoint POST /api/query."""

    question: str = Field(
        ...,
        min_length=3,
        max_length=1000,
        description="Pergunta de negócio em linguagem natural.",
        examples=["Qual o produto mais vendido?"],
    )


class QuestionResponse(BaseModel):
    """Corpo da resposta contendo o resultado completo do pipeline de consulta."""

    question: str = Field(description="A pergunta original feita.")
    sql_generated: str = Field(description="A consulta SQL gerada pela IA.")
    columns: list[str] = Field(description="Nomes das colunas do resultado da consulta.")
    rows: list[list] = Field(description="Dados das linhas do resultado da consulta.")
    summary: str = Field(description="Análise em linguagem natural gerada pela IA.")


class HealthResponse(BaseModel):
    """Corpo da resposta para o endpoint de verificação de saúde."""

    status: str = "ok"
    service: str = "Data Intelligence API"


class ErrorResponse(BaseModel):
    """Corpo da resposta de erro padrão."""

    detail: str = Field(description="Descrição do erro legível por humanos.")
