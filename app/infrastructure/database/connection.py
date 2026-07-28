"""
Gerenciamento de conexão SQLite.

Responsável por abrir, fechar e fornecer conexões com o banco de
dados SQLite para as implementações de repositório.
"""

import sqlite3
from typing import Generator


def get_db_connection(db_path: str) -> Generator[sqlite3.Connection, None, None]:
    """
    Fornece (yield) uma conexão SQLite somente leitura e a fecha ao final.

    Usa o modo URI com ?mode=ro para impor acesso somente leitura no
    nível do driver do banco de dados, impedindo qualquer operação de
    escrita independentemente do conteúdo SQL.

    Args:
        db_path: Caminho para o arquivo do banco de dados SQLite.

    Yields:
        Uma sqlite3.Connection configurada com Row factory.
    """
    conn = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
    finally:
        conn.close()