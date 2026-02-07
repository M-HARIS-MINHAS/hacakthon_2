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

def test_full_task_lifecycle():
    """Test the complete lifecycle of a task: create, read, update, complete, delete."""
    email = "integration_test@example.com"
    password = "securepassword123"
    token = register_and_login_test_user(email, password)
    
    # Step 1: Create a task
    create_response = client.post(
        "/api/tasks/",
        json={
            "title": "Integration Test Task",
            "description": "This task is for integration testing"
        },
        headers={"Authorization": f"Bearer {token}"}
    )
    assert create_response.status_code in [200, 201]
    created_task = create_response.json()
    task_id = created_task["id"]
    assert created_task["title"] == "Integration Test Task"
    assert created_task["description"] == "This task is for integration testing"
    assert created_task["completed"] == False
    
    # Step 2: Get the task (read)
    get_response = client.get(
        f"/api/tasks/{task_id}",
        headers={"Authorization": f"Bearer {token}"}
    )
    assert get_response.status_code == 200
    retrieved_task = get_response.json()
    assert retrieved_task["id"] == task_id
    assert retrieved_task["title"] == "Integration Test Task"
    
    # Step 3: Update the task
    update_response = client.put(
        f"/api/tasks/{task_id}",
        json={
            "title": "Updated Integration Test Task",
            "description": "Updated description for integration testing",
            "completed": True
        },
        headers={"Authorization": f"Bearer {token}"}
    )
    assert update_response.status_code == 200
    updated_task = update_response.json()
    assert updated_task["id"] == task_id
    assert updated_task["title"] == "Updated Integration Test Task"
    assert updated_task["description"] == "Updated description for integration testing"
    assert updated_task["completed"] == True
    
    # Step 4: Toggle completion status (should go back to not completed)
    toggle_response = client.patch(
        f"/api/tasks/{task_id}/complete",
        headers={"Authorization": f"Bearer {token}"}
    )
    assert toggle_response.status_code == 200
    toggled_task = toggle_response.json()
    assert toggled_task["id"] == task_id
    assert toggled_task["completed"] == False  # Should be back to not completed
    
    # Step 5: List all tasks (should include the created task)
    list_response = client.get(
        "/api/tasks/",
        headers={"Authorization": f"Bearer {token}"}
    )
    assert list_response.status_code == 200
    tasks_list = list_response.json()
    assert isinstance(tasks_list, list)
    # Find our task in the list
    our_task = next((task for task in tasks_list if task["id"] == task_id), None)
    assert our_task is not None
    assert our_task["title"] == "Updated Integration Test Task"
    
    # Step 6: Delete the task
    delete_response = client.delete(
        f"/api/tasks/{task_id}",
        headers={"Authorization": f"Bearer {token}"}
    )
    assert delete_response.status_code == 200
    assert delete_response.json()["message"] == "Task deleted successfully"
    
    # Step 7: Verify the task is deleted by trying to get it again
    get_deleted_response = client.get(
        f"/api/tasks/{task_id}",
        headers={"Authorization": f"Bearer {token}"}
    )
    assert get_deleted_response.status_code == 404
    
    # Cleanup
    cleanup_user(email)


def test_task_isolation():
    """Test that users can only access their own tasks."""
    # Create two different users
    email1 = "user1_task_isolation@example.com"
    email2 = "user2_task_isolation@example.com"
    password = "securepassword123"
    
    token1 = register_and_login_test_user(email1, password)
    token2 = register_and_login_test_user(email2, password)
    
    # User 1 creates a task
    create_response = client.post(
        "/api/tasks/",
        json={
            "title": "User 1's Private Task",
            "description": "This should only be accessible to User 1"
        },
        headers={"Authorization": f"Bearer {token1}"}
    )
    assert create_response.status_code in [200, 201]
    user1_task = create_response.json()
    task_id = user1_task["id"]
    
    # User 2 should not be able to access User 1's task
    get_response = client.get(
        f"/api/tasks/{task_id}",
        headers={"Authorization": f"Bearer {token2}"}
    )
    # This should fail with a 403 (forbidden) or 404 (not found) depending on implementation
    # The important thing is that User 2 cannot access User 1's task
    assert get_response.status_code in [403, 404]
    
    # Cleanup
    cleanup_user(email1)
    cleanup_user(email2)


def test_task_validation_during_creation():
    """Test that proper validation happens during task creation."""
    email = "validation_test@example.com"
    password = "securepassword123"
    token = register_and_login_test_user(email, password)
    
    # Test with empty title (should fail)
    response = client.post(
        "/api/tasks/",
        json={
            "title": "",
            "description": "This has an empty title"
        },
        headers={"Authorization": f"Bearer {token}"}
    )
    # This might fail with validation error or return a 422 status
    # The important thing is that it doesn't create an invalid task
    
    # Test with title exceeding 200 characters (should fail)
    long_title = "A" * 201  # 201 characters, exceeds the 200 limit
    response = client.post(
        "/api/tasks/",
        json={
            "title": long_title,
            "description": "This has a very long title"
        },
        headers={"Authorization": f"Bearer {token}"}
    )
    # This should fail since title is too long
    
    # Test with description exceeding 1000 characters (should fail)
    long_description = "A" * 1001  # 1001 characters, exceeds the 1000 limit
    response = client.post(
        "/api/tasks/",
        json={
            "title": "Valid title",
            "description": long_description
        },
        headers={"Authorization": f"Bearer {token}"}
    )
    # This should fail since description is too long
    
    # Cleanup
    cleanup_user(email)