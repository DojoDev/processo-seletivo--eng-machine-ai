"""
Configuração e definições da aplicação.

Responsável por carregar variáveis de ambiente e expor
valores de configuração tipados (caminho do banco de dados, chaves de API, etc.).
"""

from functools import lru_cache
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Configurações da aplicação carregadas de variáveis de ambiente / arquivo .env."""

    DATABASE_PATH: str = "vendas_ficticias.db"
    GEMINI_API_KEY: str = ""
    GEMINI_MODEL: str = "gemini-3.6-flash"

    model_config = {"env_file": ".env", "env_file_encoding": "utf-8"}


@lru_cache
def get_settings() -> Settings:
    """Retorna uma instância cacheada de Settings (singleton)."""
    return Settings()