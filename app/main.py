"""
Ponto de entrada da aplicação FastAPI.

Responsável por criar a instância do app FastAPI, registrar os routers,
e configurar o middleware e os eventos de ciclo de vida da aplicação.
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes.sales import router as sales_router


app = FastAPI(
    title="Data Intelligence API",
    description="Traduz perguntas em linguagem natural para consultas SQL, "
    "executa essas consultas em um banco de dados de vendas e retorna resultados analíticos.",
    version="1.0.0",
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://127.0.0.1:3000",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(sales_router, prefix="/api", tags=["Query"])