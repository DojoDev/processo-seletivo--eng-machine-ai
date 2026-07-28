"""
Entidade Sale.

Define o modelo de domínio Sale que representa um único registro de venda.
Esta é uma estrutura de dados pura, sem dependências de infraestrutura.
"""

from dataclasses import dataclass
from typing import Optional


@dataclass
class Sale:
    """Entidade de domínio que representa um único registro de venda."""

    id: Optional[int]
    data: str
    produto: str
    valor_unidade: float
    quantidade: int
    total: float
    forma_pagamento: str
    parcelado: str