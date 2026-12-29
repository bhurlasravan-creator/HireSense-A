
from datetime import datetime, timezone

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="HireSense AI API",
    description="AI-powered Resume Intelligence and Job Matching Platform",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def root():
    return {
        "project": "HireSense AI",
        "message": "Welcome to HireSense AI API",
        "version": "1.0.0",
        "status": "running"
    }


@app.get("/api/v1/health")
def health_check():
    return {
        "status": "healthy",
        "service": "HireSense AI Backend",
        "timestamp": datetime.now(timezone.utc).isoformat()
    }


@app.get("/api/v1/dashboard/stats")
def dashboard_stats():
    return {
        "total_resumes": 0,
        "total_jobs": 0,
        "total_analyses": 0,
        "average_match_score": 0,
        "message": "Dashboard API is ready"
    }
