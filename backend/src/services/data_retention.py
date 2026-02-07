"""
User data retention policy implementation (T098).
"""
from sqlmodel import Session, select
from datetime import datetime, timedelta
from ..models.task import User, Task
from ..db import engine
from loguru import logger

# Data retention period: 30 days after account deactivation
RETENTION_DAYS = 30

def cleanup_deactivated_users():
    """
    Clean up user data after retention period (T098).
    This should be run periodically (e.g., via cron job).
    """
    cutoff_date = datetime.utcnow() - timedelta(days=RETENTION_DAYS)
    
    with Session(engine) as session:
        # Find deactivated users older than retention period
        deactivated_users = session.exec(
            select(User).where(
                User.is_active == False,
                User.updated_at < cutoff_date
            )
        ).all()
        
        deleted_count = 0
        for user in deactivated_users:
            # Delete user's tasks (CASCADE should handle this, but explicit for clarity)
            user_tasks = session.exec(
                select(Task).where(Task.user_id == user.id)
            ).all()
            
            for task in user_tasks:
                session.delete(task)
            
            # Delete user
            session.delete(user)
            deleted_count += 1
            
            logger.info(
                f"Deleted user data after retention period",
                extra={
                    "user_id": user.id,
                    "email": user.email,
                    "deactivated_at": user.updated_at.isoformat()
                }
            )
        
        session.commit()
        logger.info(f"Data retention cleanup completed. Deleted {deleted_count} user(s).")
        
        return deleted_count

