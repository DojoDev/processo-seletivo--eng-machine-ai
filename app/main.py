"""
FastAPI application entry point.

Responsible for creating the FastAPI app instance, registering routers,
and configuring application-level middleware and lifecycle events.
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes.sales import router as sales_router


app = FastAPI(
    title="Data Intelligence API",
    description="Translates natural language questions into SQL queries, "
    "executes them against a sales database, and returns analytical results.",
    version="1.0.0",
)

# CORS configuration — allow the Next.js frontend during development.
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

# Register routers.
app.include_router(sales_router, prefix="/api", tags=["Query"])
