from fastapi import APIRouter
import os

router = APIRouter()


@router.get("/")
def health_check():
    """
    Basic health check.
    """
    return {
        "status": "ok",
        "message": "API is running"
    }


@router.get("/ready")
def readiness_check():
    """
    Readiness check for dependencies.
    """
    checks = {
        "api": "ok",
        "groq_api_key": "ok" if os.getenv("GROQ_API_KEY") else "missing",
        "serpapi_key": "ok" if os.getenv("SERPAPI_KEY") else "missing",
        "google_maps_key": "ok" if os.getenv("GOOGLE_API_KEY") else "missing",
    }

    overall_status = "ok" if all(v == "ok" for v in checks.values()) else "degraded"

    return {
        "status": overall_status,
        "checks": checks
    }