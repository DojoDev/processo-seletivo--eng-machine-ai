"""
Porta (interface) do repositório de vendas.

Define o contrato abstrato para persistir e recuperar entidades Sale.
Implementações concretas (ex.: SQLite) ficam na camada de infraestrutura.
"""

from abc import ABC, abstractmethod


class SaleRepository(ABC):
    """Interface abstrata para persistência de dados de vendas."""

    @abstractmethod
    def execute_raw_query(self, sql: str) -> tuple[list[str], list[tuple]]:
        """
        Executa uma consulta SQL validada e somente leitura no banco de dados.

        Args:
            sql: Uma string de consulta SELECT (deve estar pré-validada).

        Returns:
            Uma tupla de (nomes_das_colunas, linhas), onde linhas é uma lista de tuplas.
        """

    @abstractmethod
    def get_schema(self) -> str:
        """
        Retorna o DDL do banco de dados (instruções CREATE TABLE).

        Usado para fornecer contexto ao modelo de IA para geração de SQL.
        """