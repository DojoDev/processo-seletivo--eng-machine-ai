"""
Caso de uso: Consultar dados de vendas.

Orquestra a busca de registros de vendas no repositório.
Recebe uma porta SaleRepository via injeção de dependência.
Mantido como um wrapper simples para possíveis futuros endpoints de consulta direta.
"""

from app.domain.ports.sale_repository import SaleRepository


class QuerySalesUseCase:
    """Executa uma consulta SQL pré-construída diretamente (para endpoints auxiliares)."""

    def __init__(self, sale_repository: SaleRepository):
        self._repository = sale_repository

    def execute(self, sql: str) -> tuple[list[str], list[tuple]]:
        """
        Executa uma consulta SQL validada e retorna os resultados.

        Args:
            sql: Uma string de consulta SELECT pré-validada.

        Returns:
            Uma tupla de (nomes_das_colunas, linhas).
        """
        return self._repository.execute_raw_query(sql)