"""
Caso de uso: Fazer uma pergunta de negócio usando linguagem natural.

Este é o caso de uso principal da aplicação. Ele orquestra todo o
pipeline: pergunta → SQL gerado pela IA → validação → execução → resumo.
"""

import re
from dataclasses import dataclass

from app.domain.ports.ai_service import AIService
from app.domain.ports.sale_repository import SaleRepository


@dataclass
class QuestionResult:
    """Objeto de valor que armazena o resultado completo do pipeline de uma pergunta."""

    question: str
    sql_generated: str
    columns: list[str]
    rows: list[tuple]
    summary: str


# Padrões que indicam uma instrução SQL não-SELECT (destrutiva).
_FORBIDDEN_PATTERNS = re.compile(
    r"\b(INSERT|UPDATE|DELETE|DROP|ALTER|CREATE|REPLACE|ATTACH|DETACH|PRAGMA|VACUUM|REINDEX)\b",
    re.IGNORECASE,
)


def _validate_sql(sql: str) -> str:
    """
    Valida que o SQL é uma instrução SELECT segura e somente leitura.

    Remove marcações de código markdown se presentes, garante que a consulta
    comece com SELECT e rejeita quaisquer palavras-chave destrutivas.

    Raises:
        ValueError: Se o SQL for inválido ou contiver operações não permitidas.
    """
    # Remove marcações de código markdown que o Gemini pode incluir.
    cleaned = sql.strip()
    cleaned = re.sub(r"^```(?:sql)?\s*", "", cleaned)
    cleaned = re.sub(r"\s*```$", "", cleaned)
    cleaned = cleaned.strip().rstrip(";")

    if not cleaned:
        raise ValueError("A IA não gerou uma consulta SQL válida.")

    if not cleaned.lstrip().upper().startswith("SELECT"):
        raise ValueError(
            f"Apenas consultas SELECT são permitidas. Recebido: {cleaned[:50]}..."
        )

    if _FORBIDDEN_PATTERNS.search(cleaned):
        raise ValueError(
            "A consulta contém operações não permitidas (INSERT, DROP, etc.)."
        )

    return cleaned


class AskQuestionUseCase:
    """
    Orquestra todo o pipeline de perguntas e respostas.

    Fluxo:
        1. Buscar o DDL do banco de dados via SaleRepository.get_schema().
        2. Enviar pergunta + DDL para AIService.generate_sql().
        3. Validar o SQL gerado (barreira de segurança).
        4. Executar o SQL via SaleRepository.execute_raw_query().
        5. Enviar os resultados para AIService.generate_summary().
        6. Retornar o QuestionResult completo.
    """

    def __init__(self, sale_repository: SaleRepository, ai_service: AIService):
        self._repository = sale_repository
        self._ai_service = ai_service

    def execute(self, question: str) -> QuestionResult:
        """Executa o pipeline completo para uma pergunta do usuário."""
        schema_ddl = self._repository.get_schema()

        raw_sql = self._ai_service.generate_sql(question, schema_ddl)

        validated_sql = _validate_sql(raw_sql)

        columns, rows = self._repository.execute_raw_query(validated_sql)

        summary = self._ai_service.generate_summary(question, columns, rows)

        return QuestionResult(
            question=question,
            sql_generated=validated_sql,
            columns=columns,
            rows=[tuple(row) for row in rows],
            summary=summary,
        )