"""
Performance monitoring middleware (T103).
"""
from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import Response
import time
from loguru import logger
from typing import Callable

class PerformanceMonitoringMiddleware(BaseHTTPMiddleware):
    """Middleware to monitor request performance."""
    
    async def dispatch(self, request: Request, call_next: Callable) -> Response:
        start_time = time.time()
        
        # Process request
        response = await call_next(request)
        
        # Calculate processing time
        process_time = time.time() - start_time
        
        # Log slow requests (T103)
        if process_time > 1.0:  # Log requests taking more than 1 second
            logger.warning(
                "Slow request detected",
                extra={
                    "path": request.url.path,
                    "method": request.method,
                    "process_time": process_time,
                    "status_code": response.status_code
                }
            )
        
        # Add performance header
        response.headers["X-Process-Time"] = str(process_time)
        
        return response

