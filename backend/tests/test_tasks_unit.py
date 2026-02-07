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

def cleanup_task(user_id: str, title: str):
    with Session(engine) as session:
        statement = delete(Task).where(Task.user_id == user_id, Task.title == title)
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

def test_create_task():
    email = "task_test@example.com"
    password = "securepassword123"
    token = register_and_login_test_user(email, password)
    
    # Test creating a valid task
    response = client.post(
        "/api/tasks/",  # Updated to the correct path
        json={
            "title": "Test Task",
            "description": "This is a test task description"
        },
        headers={"Authorization": f"Bearer {token}"}
    )
    assert response.status_code in [200, 201]  # Either success or created
    
    # Verify the response contains the expected fields
    data = response.json()
    assert "id" in data
    assert data["title"] == "Test Task"
    assert data["description"] == "This is a test task description"
    assert "user_id" in data
    
    # Cleanup
    cleanup_user(email)


def test_get_tasks():
    email = "get_tasks_test@example.com"
    password = "securepassword123"
    token = register_and_login_test_user(email, password)
    
    # Test getting tasks for a user (should be empty initially)
    response = client.get(
        "/api/tasks/",
        headers={"Authorization": f"Bearer {token}"}
    )
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)  # Should return an empty list or list of tasks
    
    # Cleanup
    cleanup_user(email)


def test_update_task():
    email = "update_task_test@example.com"
    password = "securepassword123"
    token = register_and_login_test_user(email, password)
    
    # First, create a task to update
    create_response = client.post(
        "/api/tasks/",
        json={
            "title": "Initial Task Title",
            "description": "Initial description"
        },
        headers={"Authorization": f"Bearer {token}"}
    )
    assert create_response.status_code in [200, 201]
    task_data = create_response.json()
    task_id = task_data["id"]
    
    # Now update the task
    update_response = client.put(
        f"/api/tasks/{task_id}",
        json={
            "title": "Updated Task Title",
            "description": "Updated description",
            "completed": True
        },
        headers={"Authorization": f"Bearer {token}"}
    )
    assert update_response.status_code == 200
    updated_data = update_response.json()
    assert updated_data["title"] == "Updated Task Title"
    assert updated_data["description"] == "Updated description"
    assert updated_data["completed"] == True
    
    # Cleanup
    cleanup_user(email)


def test_delete_task():
    email = "delete_task_test@example.com"
    password = "securepassword123"
    token = register_and_login_test_user(email, password)
    
    # First, create a task to delete
    create_response = client.post(
        "/api/tasks/",
        json={
            "title": "Task to Delete",
            "description": "This will be deleted"
        },
        headers={"Authorization": f"Bearer {token}"}
    )
    assert create_response.status_code in [200, 201]
    task_data = create_response.json()
    task_id = task_data["id"]
    
    # Now delete the task
    delete_response = client.delete(
        f"/api/tasks/{task_id}",
        headers={"Authorization": f"Bearer {token}"}
    )
    assert delete_response.status_code == 200
    assert delete_response.json()["message"] == "Task deleted successfully"
    
    # Verify the task is gone by trying to get it
    get_response = client.get(
        f"/api/tasks/{task_id}",
        headers={"Authorization": f"Bearer {token}"}
    )
    assert get_response.status_code == 404
    
    # Cleanup
    cleanup_user(email)


def test_toggle_task_completion():
    email = "toggle_task_test@example.com"
    password = "securepassword123"
    token = register_and_login_test_user(email, password)
    
    # First, create a task
    create_response = client.post(
        "/api/tasks/",
        json={
            "title": "Toggle Completion Task",
            "description": "Task to test completion toggle"
        },
        headers={"Authorization": f"Bearer {token}"}
    )
    assert create_response.status_code in [200, 201]
    task_data = create_response.json()
    task_id = task_data["id"]
    
    # Initially, task should be marked as not completed
    assert task_data["completed"] == False
    
    # Toggle the completion status
    toggle_response = client.patch(
        f"/api/tasks/{task_id}/complete",
        headers={"Authorization": f"Bearer {token}"}
    )
    assert toggle_response.status_code == 200
    toggled_data = toggle_response.json()
    assert toggled_data["completed"] == True  # Should now be completed
    
    # Toggle again to set it back to not completed
    toggle_response_2 = client.patch(
        f"/api/tasks/{task_id}/complete",
        headers={"Authorization": f"Bearer {token}"}
    )
    assert toggle_response_2.status_code == 200
    toggled_data_2 = toggle_response_2.json()
    assert toggled_data_2["completed"] == False  # Should now be not completed
    
    # Cleanup
    cleanup_user(email)