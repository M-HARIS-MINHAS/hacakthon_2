from fastapi import FastAPI, Request, Response
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from slowapi.errors import RateLimitExceeded
from .routes import auth
from .routes import tasks
from .db import create_db_and_tables, engine
from .middleware.performance import PerformanceMonitoringMiddleware
from sqlmodel import Session, select
from datetime import datetime
import signal
import sys
import atexit
from typing import Dict, Any

# Initialize rate limiter (T096)
from .middleware.rate_limit import apply_rate_limits

app = FastAPI(
    title="Todo API",
    version="1.0.0",
    description="RESTful API for task management with authentication",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Apply rate limiting
apply_rate_limits(app)

# Add performance monitoring middleware (T103)
app.add_middleware(PerformanceMonitoringMiddleware)

# Add CORS middleware to allow requests from the frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace with specific frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Security headers middleware (T106)
@app.middleware("http")
async def add_security_headers(request: Request, call_next):
    response = await call_next(request)
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["X-XSS-Protection"] = "1; mode=block"
    response.headers["Strict-Transport-Security"] = "max-age=31536000; includeSubDomains"
    response.headers["Content-Security-Policy"] = "default-src 'self'"
    return response

# Include the authentication and task routes
app.include_router(auth.router, prefix="/auth", tags=["authentication"])
app.include_router(tasks.router, prefix="/api/tasks", tags=["tasks"])

@app.on_event("startup")
def on_startup():
    """Create database tables on startup."""
    create_db_and_tables()

@app.on_event("shutdown")
async def on_shutdown():
    """Graceful shutdown handler (T102)."""
    print("Shutting down gracefully...")
    # Close database connections
    engine.dispose()
    print("Database connections closed.")

# Graceful shutdown signal handlers (T102)
def signal_handler(sig, frame):
    """Handle shutdown signals gracefully."""
    print("\nReceived shutdown signal, shutting down gracefully...")
    engine.dispose()
    sys.exit(0)

signal.signal(signal.SIGINT, signal_handler)
signal.signal(signal.SIGTERM, signal_handler)
atexit.register(lambda: engine.dispose())

@app.get("/")
def read_root():
    """Root endpoint."""
    return {"message": "Welcome to the Todo API", "docs": "/docs"}

@app.get("/health")
def health_check(request: Request):
    """Enhanced health check endpoint (T101). Rate limiting handled by middleware (T096)."""
    """Enhanced health check endpoint (T101)."""
    try:
        # Check database connection
        with Session(engine) as session:
            session.exec(select(1))
        
        return {
            "status": "healthy",
            "timestamp": datetime.utcnow().isoformat(),
            "database": "connected",
            "version": "1.0.0"
        }
    except Exception as e:
        return JSONResponse(
            status_code=503,
            content={
                "status": "unhealthy",
                "timestamp": datetime.utcnow().isoformat(),
                "database": "disconnected",
                "error": str(e)
            }
        )