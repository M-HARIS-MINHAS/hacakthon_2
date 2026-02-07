from loguru import logger
import sys

# Configure logging
logger.remove()  # Remove default handler
logger.add(
    sys.stdout,
    format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | <level>{level: <8}</level> | <cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> - <level>{message}</level>",
    level="INFO"
)

# Add a file handler for persistent logs
logger.add("logs/auth_events.log", rotation="10 MB", retention="10 days", level="INFO")

def log_auth_event(event_type: str, user_id: str = None, email: str = None, details: dict = None):
    """
    Log authentication events with structured information and alerting (T108).
    
    Args:
        event_type (str): Type of authentication event (e.g., login, logout, registration)
        user_id (str, optional): User ID associated with the event
        email (str, optional): Email associated with the event
        details (dict, optional): Additional details about the event
    """
    log_data = {
        "event_type": event_type,
        "user_id": user_id,
        "email": email,
        "details": details
    }
    
    # Check for alert conditions (T108)
    if details and details.get("alert") == "authentication_failure":
        # Multiple failed attempts from same IP could trigger alert
        logger.error("ALERT: Authentication failure detected | {log_data}", log_data=log_data)
    elif event_type == "login":
        logger.info("User login event | {log_data}", log_data=log_data)
    elif event_type == "logout":
        logger.info("User logout event | {log_data}", log_data=log_data)
    elif event_type == "registration":
        logger.info("User registration event | {log_data}", log_data=log_data)
    elif event_type == "failed_login":
        logger.warning("Failed login attempt | {log_data}", log_data=log_data)
    elif event_type == "token_refresh":
        logger.info("Token refresh event | {log_data}", log_data=log_data)
    else:
        logger.info("Authentication event | {log_data}", log_data=log_data)