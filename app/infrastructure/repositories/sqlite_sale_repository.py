"""
Implementação SQLite da porta SaleRepository.

Implementa a interface abstrata SaleRepository usando consultas
SQLite puras por meio do módulo de conexão.
"""

import sqlite3

from app.domain.ports.sale_repository import SaleRepository


class SQLiteSaleRepository(SaleRepository):
    """Repositório concreto que lê dados de vendas do SQLite."""

    def __init__(self, connection: sqlite3.Connection):
        self._conn = connection

    def execute_raw_query(self, sql: str) -> tuple[list[str], list[tuple]]:
        """
        Executa uma consulta SQL somente leitura e retorna resultados estruturados.

        Args:
            sql: Uma string de consulta SELECT validada.

        Returns:
            Uma tupla de (nomes_das_colunas, linhas).

        Raises:
            sqlite3.Error: Se a consulta falhar no nível do banco de dados.
        """
        cursor = self._conn.execute(sql)
        columns = [description[0] for description in cursor.description]
        rows = cursor.fetchall()
        return columns, [tuple(row) for row in rows]

    def get_schema(self) -> str:
        """
        Recupera o DDL completo do banco de dados a partir do sqlite_master.

        Returns:
            Uma string contendo todas as instruções CREATE TABLE,
            separadas por quebras de linha.
        """
        cursor = self._conn.execute(
            "SELECT sql FROM sqlite_master WHERE type='table' AND sql IS NOT NULL"
        )
        schemas = [row[0] for row in cursor.fetchall()]
        return "\n\n".join(schemas)