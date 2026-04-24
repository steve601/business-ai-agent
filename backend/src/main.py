from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from src.api.routes.business import router as business_router
from src.api.routes.health import router as health_router
import sys
sys.stdout.reconfigure(encoding='utf-8')

app = FastAPI(
    title="AI Business-in-a-Box API",
    description="Generate a complete business using AI agents",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(
    business_router,
    prefix="/api/business",
    tags=["Business"]
)

app.include_router(
    health_router,
    prefix="/api/health",
    tags=["Health"]
)

def root():
    return {
        "message": "AI Business-in-a-Box API is running "
    }