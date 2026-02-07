from fastapi.testclient import TestClient
from src.main import app
from src.db import engine
from sqlmodel import Session, delete
from src.models.task import User, Task
import pytest

client = TestClient(app)

# Helper functions to clean up test data
def cleanup_user(email: str):
    with Session(engine) as session:
        statement = delete(User).where(User.email == email)
        session.exec(statement)
        session.commit()

def register_and_login_test_user(email: str, password: str) -> str:
    """Helper to register and login a user, returning the JWT token."""
    # Clean up any existing user
    cleanup_user(email)
    
    # Register user
    register_response = client.post(
        "/auth/register",
        json={"email": email, "password": password}
    )
    assert register_response.status_code == 200
    
    # Login user
    login_response = client.post(
        "/auth/login",
        json={"email": email, "password": password}
    )
    assert login_response.status_code == 200
    
    return login_response.json()["access_token"]

def test_filter_and_sort_functionality():
    """Test the filter and sort functionality of the task listing endpoint."""
    email = "filter_sort_test@example.com"
    password = "securepassword123"
    token = register_and_login_test_user(email, password)
    
    # Create multiple tasks with different properties
    tasks_data = [
        {"title": "Task 1", "description": "First task", "completed": False},
        {"title": "Task 2", "description": "Second task", "completed": True},
        {"title": "Alpha Task", "description": "Task that comes first alphabetically", "completed": False},
        {"title": "Zulu Task", "description": "Task that comes last alphabetically", "completed": True},
        {"title": "Middle Task", "description": "Task in the middle", "completed": False}
    ]
    
    created_tasks = []
    for task_data in tasks_data:
        response = client.post(
            "/api/tasks/",
            json=task_data,
            headers={"Authorization": f"Bearer {token}"}
        )
        assert response.status_code in [200, 201]
        created_tasks.append(response.json())
    
    # Test filtering by status (completed/pending)
    # Get completed tasks only
    completed_response = client.get(
        "/api/tasks/?status=completed",
        headers={"Authorization": f"Bearer {token}"}
    )
    assert completed_response.status_code == 200
    completed_tasks = completed_response.json()
    for task in completed_tasks:
        assert task["completed"] is True
    
    # Get pending tasks only
    pending_response = client.get(
        "/api/tasks/?status=pending",
        headers={"Authorization": f"Bearer {token}"}
    )
    assert pending_response.status_code == 200
    pending_tasks = pending_response.json()
    for task in pending_tasks:
        assert task["completed"] is False
    
    # Test sorting by title (ascending order)
    title_sort_response = client.get(
        "/api/tasks/?sort=title",
        headers={"Authorization": f"Bearer {token}"}
    )
    assert title_sort_response.status_code == 200
    title_sorted_tasks = title_sort_response.json()
    
    # Check that titles are in alphabetical order
    titles = [task["title"] for task in title_sorted_tasks]
    assert titles == sorted(titles), f"Titles were not sorted: {titles}"
    
    # Test sorting by creation date (default, descending order)
    date_sort_response = client.get(
        "/api/tasks/?sort=created",
        headers={"Authorization": f"Bearer {token}"}
    )
    assert date_sort_response.status_code == 200
    date_sorted_tasks = date_sort_response.json()
    
    # Check that tasks are in reverse chronological order (newest first)
    timestamps = [task["created_at"] for task in date_sorted_tasks]
    sorted_timestamps = sorted(timestamps, reverse=True)
    assert timestamps == sorted_timestamps, f"Dates were not sorted correctly: {timestamps}"
    
    # Test combined filtering and sorting
    combined_response = client.get(
        "/api/tasks/?status=completed&sort=title",
        headers={"Authorization": f"Bearer {token}"}
    )
    assert combined_response.status_code == 200
    combined_results = combined_response.json()
    
    # Verify all returned tasks are completed
    for task in combined_results:
        assert task["completed"] is True
    
    # Verify they are sorted by title
    titles = [task["title"] for task in combined_results]
    assert titles == sorted(titles), f"Combined filter/sort failed for titles: {titles}"
    
    # Cleanup
    cleanup_user(email)