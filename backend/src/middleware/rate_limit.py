"""
Rate limiting middleware (T096).
Applies rate limits to specific routes.
"""
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
from fastapi import Request, HTTPException, status

# Global rate limiter instance
limiter = Limiter(key_func=get_remote_address)

def apply_rate_limits(app):
    """Apply rate limiting to the FastAPI app."""
    app.state.limiter = limiter
    app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)
    
    # Apply specific rate limits to routes via decorators in route files
    # This is handled by using @limiter.limit() decorators in route handlers

