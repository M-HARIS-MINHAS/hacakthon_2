from fastapi import APIRouter, Depends, HTTPException, status, Request
from sqlmodel import Session, select
from typing import List, Optional
from ..schemas import TaskCreate, TaskRead, TaskUpdate
from ..models.task import Task
from ..db import engine
from ..repository.task_repository import (
    get_user_tasks, get_task_by_id, create_task, update_task,
    delete_task, toggle_task_completion
)
from ..middleware.auth_middleware import retrieve_user_id_from_request
from ..logging.task_logger import log_task_operation

router = APIRouter()

@router.get("/", response_model=List[TaskRead])
def read_tasks(
    request: Request,
    status: Optional[str] = None,
    sort: Optional[str] = "created",
    search: Optional[str] = None,
    offset: Optional[int] = 0,
    limit: Optional[int] = 20
):
    """Get all tasks for the authenticated user with optional filtering, sorting, and searching."""
    # Rate limiting is handled by middleware (T096)
    user_id = retrieve_user_id_from_request(request)
    details = {"status": status, "sort": sort, "search": search, "offset": offset, "limit": limit}

    log_task_operation("list", user_id, None, details)

    with Session(engine) as session:
        tasks = get_user_tasks(session, user_id, status, sort, search, offset, limit)
        return tasks

@router.post("/", response_model=TaskRead)
def create_task_endpoint(
    request: Request,
    task: TaskCreate
):
    """Create a new task for the authenticated user."""
    user_id = retrieve_user_id_from_request(request)
    with Session(engine) as session:
        db_task = create_task(session, user_id, task.title, task.description)

        # Log the task creation
        log_task_operation("create", user_id, db_task.id, {"title": db_task.title, "description": db_task.description})

        return db_task

@router.get("/{task_id}", response_model=TaskRead)
def read_task(
    request: Request,
    task_id: int
):
    """Get a specific task by ID."""
    user_id = retrieve_user_id_from_request(request)
    with Session(engine) as session:
        db_task = get_task_by_id(session, task_id, user_id)
        if not db_task:
            # Log failed read attempt
            log_task_operation("failed_read", user_id, task_id, {"reason": "not_found"})

            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Task not found"
            )

        # Log successful read
        log_task_operation("read", user_id, task_id, {"title": db_task.title})

        return db_task

@router.put("/{task_id}", response_model=TaskRead)
def update_task_endpoint(
    request: Request,
    task_id: int,
    task: TaskUpdate
):
    """Update a specific task by ID."""
    user_id = retrieve_user_id_from_request(request)
    with Session(engine) as session:
        db_task = update_task(
            session,
            task_id,
            user_id,
            title=task.title,
            description=task.description,
            completed=task.completed
        )
        if not db_task:
            # Log failed update attempt
            log_task_operation("failed_update", user_id, task_id, {"reason": "not_found"})

            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Task not found"
            )

        # Log successful update
        log_task_operation("update", user_id, task_id, {
            "title": getattr(task, 'title', 'unchanged'),
            "description": getattr(task, 'description', 'unchanged'),
            "completed": getattr(task, 'completed', 'unchanged')
        })

        return db_task

@router.delete("/{task_id}")
def delete_task_endpoint(
    request: Request,
    task_id: int
):
    """Delete a specific task by ID."""
    user_id = retrieve_user_id_from_request(request)
    with Session(engine) as session:
        success = delete_task(session, task_id, user_id)
        if not success:
            # Log failed delete attempt
            log_task_operation("failed_delete", user_id, task_id, {"reason": "not_found"})

            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Task not found"
            )

        # Log successful deletion
        log_task_operation("delete", user_id, task_id, {"result": "success"})

        return {"message": "Task deleted successfully"}

@router.patch("/{task_id}/complete", response_model=TaskRead)
def toggle_task_complete(
    request: Request,
    task_id: int
):
    """Toggle the completion status of a specific task."""
    user_id = retrieve_user_id_from_request(request)
    with Session(engine) as session:
        db_task = toggle_task_completion(session, task_id, user_id)
        if not db_task:
            # Log failed toggle attempt
            log_task_operation("failed_toggle_completion", user_id, task_id, {"reason": "not_found"})

            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Task not found"
            )

        # Log successful toggle completion
        log_task_operation("toggle_completion", user_id, task_id, {"completed": db_task.completed})

        return db_task