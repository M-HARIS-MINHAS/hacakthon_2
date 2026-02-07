from sqlmodel import Session, select
from sqlalchemy import func
from typing import List, Optional
from ..models.task import Task, User
from ..db import engine

def get_user_tasks(session: Session, user_id: str, status: Optional[str] = None, sort: Optional[str] = "created", search: Optional[str] = None, offset: Optional[int] = 0, limit: Optional[int] = 20) -> List[Task]:
    """Get all tasks for a specific user, optionally filtered by status and sorted."""
    statement = select(Task).where(Task.user_id == user_id)

    if status:
        if status == "completed":
            statement = statement.where(Task.completed == True)
        elif status == "pending":
            statement = statement.where(Task.completed == False)

    # Add search functionality
    if search:
        # Search in both title and description fields
        search_pattern = f"%{search}%"
        statement = statement.where(
            (Task.title.ilike(search_pattern)) |
            (Task.description.ilike(search_pattern))
        )

    # Add sorting
    if sort == "title":
        statement = statement.order_by(Task.title.asc())
    else:  # default or "created"
        statement = statement.order_by(Task.created_at.desc())

    # Apply pagination
    statement = statement.offset(offset).limit(limit)

    return session.exec(statement).all()

def count_user_tasks(session: Session, user_id: str, status: Optional[str] = None) -> int:
    """Count all tasks for a specific user, optionally filtered by status."""
    statement = select(func.count(Task.id)).where(Task.user_id == user_id)

    if status:
        if status == "completed":
            statement = statement.where(Task.completed == True)
        elif status == "pending":
            statement = statement.where(Task.completed == False)

    return session.exec(statement).one()

def get_task_by_id(session: Session, task_id: int, user_id: str) -> Optional[Task]:
    """Get a specific task by its ID, ensuring it belongs to the user."""
    statement = select(Task).where(Task.id == task_id, Task.user_id == user_id)
    return session.exec(statement).first()

def create_task(session: Session, user_id: str, title: str, description: Optional[str] = None) -> Task:
    """Create a new task for the specified user."""
    task = Task(
        title=title,
        description=description,
        user_id=user_id
    )
    
    session.add(task)
    session.commit()
    session.refresh(task)
    
    return task

def update_task(session: Session, task_id: int, user_id: str, title: Optional[str] = None, 
                description: Optional[str] = None, completed: Optional[bool] = None) -> Optional[Task]:
    """Update an existing task for the specified user."""
    task = get_task_by_id(session, task_id, user_id)
    
    if not task:
        return None
    
    if title is not None:
        task.title = title
    if description is not None:
        task.description = description
    if completed is not None:
        task.completed = completed
    
    task.updated_at = session.exec(select(Task).where(Task.id == task_id)).first().updated_at
    session.add(task)
    session.commit()
    session.refresh(task)
    
    return task

def delete_task(session: Session, task_id: int, user_id: str) -> bool:
    """Delete a task by its ID, ensuring it belongs to the user."""
    task = get_task_by_id(session, task_id, user_id)
    
    if not task:
        return False
    
    session.delete(task)
    session.commit()
    
    return True

def toggle_task_completion(session: Session, task_id: int, user_id: str) -> Optional[Task]:
    """Toggle the completion status of a task."""
    task = get_task_by_id(session, task_id, user_id)
    
    if not task:
        return None
    
    task.completed = not task.completed
    task.updated_at = session.exec(select(Task).where(Task.id == task_id)).first().updated_at
    session.add(task)
    session.commit()
    session.refresh(task)
    
    return task