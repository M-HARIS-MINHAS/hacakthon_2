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
logger.add("logs/task_operations.log", rotation="10 MB", retention="10 days", level="INFO")

def log_task_operation(operation: str, user_id: str, task_id: int = None, details: dict = None):
    """
    Log task operations with structured information.
    
    Args:
        operation (str): Type of task operation (e.g., create, read, update, delete, toggle_completion)
        user_id (str): User ID performing the operation
        task_id (int, optional): Task ID involved in the operation
        details (dict, optional): Additional details about the operation
    """
    log_data = {
        "operation": operation,
        "user_id": user_id,
        "task_id": task_id,
        "details": details
    }
    
    if operation == "create":
        logger.info("Task creation operation | {log_data}", log_data=log_data)
    elif operation == "read":
        logger.info("Task read operation | {log_data}", log_data=log_data)
    elif operation == "update":
        logger.info("Task update operation | {log_data}", log_data=log_data)
    elif operation == "delete":
        logger.info("Task deletion operation | {log_data}", log_data=log_data)
    elif operation == "toggle_completion":
        logger.info("Task completion toggle operation | {log_data}", log_data=log_data)
    elif operation == "list":
        logger.info("Task list operation | {log_data}", log_data=log_data)
    elif operation == "search":
        logger.info("Task search operation | {log_data}", log_data=log_data)
    elif operation == "failed_read":
        logger.warning("Failed task read operation | {log_data}", log_data=log_data)
    elif operation == "failed_update":
        logger.warning("Failed task update operation | {log_data}", log_data=log_data)
    elif operation == "failed_delete":
        logger.warning("Failed task deletion operation | {log_data}", log_data=log_data)
    else:
        logger.info("Task operation | {log_data}", log_data=log_data)