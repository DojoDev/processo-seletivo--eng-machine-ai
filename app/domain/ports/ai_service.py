"""
Porta (interface) do serviço de IA.

Define o contrato abstrato para interagir com um provedor de IA/LLM.
Implementações concretas (ex.: Google Gemini) ficam na camada de infraestrutura.
"""

from abc import ABC, abstractmethod


class AIService(ABC):
    """Interface abstrata para operações de IA/LLM."""

    @abstractmethod
    def generate_sql(self, question: str, schema_ddl: str) -> str:
        """
        Gera uma consulta SQL a partir de uma pergunta em linguagem natural.

        Args:
            question: A pergunta de negócio do usuário em linguagem natural.
            schema_ddl: O DDL do banco de dados (instruções CREATE TABLE) para contexto.

        Returns:
            Uma string de consulta SQL SELECT.
        """

    @abstractmethod
    def generate_summary(
        self, question: str, columns: list[str], rows: list[tuple]
    ) -> str:
        """
        Gera um resumo em linguagem natural dos resultados da consulta.

        Args:
            question: A pergunta original do usuário.
            columns: Nomes das colunas do resultado da consulta.
            rows: Dados das linhas do resultado da consulta.

        Returns:
            Uma análise concisa e legível dos dados.
        """