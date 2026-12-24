"""
FastAPI application for tic-tac-toe REST API.
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .routers import router

# Create FastAPI app
app = FastAPI(
    title="Tic-Tac-Toe API",
    description="REST API for playing tic-tac-toe",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include game router
app.include_router(router)