"""
Comprehensive integration tests (T109).
Tests the complete flow of user authentication and task management.
"""
import pytest
from fastapi.testclient import TestClient
from backend.src.main import app
from backend.src.db import engine, create_db_and_tables
from sqlmodel import Session, select
from backend.src.models.task import User, Task
import uuid

client = TestClient(app)

@pytest.fixture(autouse=True)
def setup_db():
    """Set up test database."""
    create_db_and_tables()
    yield
    # Cleanup would go here in a real scenario

def test_complete_user_workflow():
    """Test complete user workflow: registration -> login -> create task -> update -> delete."""
    # Step 1: Register user
    register_data = {
        "email": f"test_{uuid.uuid4()}@example.com",
        "password": "testpassword123"
    }
    register_response = client.post("/auth/register", json=register_data)
    assert register_response.status_code == 200
    user_data = register_response.json()
    user_id = user_data["id"]
    
    # Step 2: Login
    login_response = client.post("/auth/login", json=register_data)
    assert login_response.status_code == 200
    token_data = login_response.json()
    token = token_data["access_token"]
    
    # Step 3: Create task
    headers = {"Authorization": f"Bearer {token}"}
    task_data = {
        "title": "Integration Test Task",
        "description": "This is a test task"
    }
    create_response = client.post("/api/tasks/", json=task_data, headers=headers)
    assert create_response.status_code == 200
    created_task = create_response.json()
    task_id = created_task["id"]
    assert created_task["title"] == "Integration Test Task"
    
    # Step 4: List tasks
    list_response = client.get("/api/tasks/", headers=headers)
    assert list_response.status_code == 200
    tasks = list_response.json()
    assert len(tasks) > 0
    assert any(t["id"] == task_id for t in tasks)
    
    # Step 5: Get specific task
    get_response = client.get(f"/api/tasks/{task_id}", headers=headers)
    assert get_response.status_code == 200
    task = get_response.json()
    assert task["id"] == task_id
    
    # Step 6: Update task
    update_data = {
        "title": "Updated Integration Test Task",
        "description": "Updated description"
    }
    update_response = client.put(f"/api/tasks/{task_id}", json=update_data, headers=headers)
    assert update_response.status_code == 200
    updated_task = update_response.json()
    assert updated_task["title"] == "Updated Integration Test Task"
    
    # Step 7: Toggle completion
    toggle_response = client.patch(f"/api/tasks/{task_id}/complete", headers=headers)
    assert toggle_response.status_code == 200
    toggled_task = toggle_response.json()
    assert toggled_task["completed"] == True
    
    # Step 8: Filter tasks
    filter_response = client.get("/api/tasks/?status=completed", headers=headers)
    assert filter_response.status_code == 200
    filtered_tasks = filter_response.json()
    assert all(t["completed"] for t in filtered_tasks)
    
    # Step 9: Delete task
    delete_response = client.delete(f"/api/tasks/{task_id}", headers=headers)
    assert delete_response.status_code == 200
    
    # Step 10: Verify deletion
    verify_response = client.get(f"/api/tasks/{task_id}", headers=headers)
    assert verify_response.status_code == 404

def test_user_isolation():
    """Test that users can only access their own tasks."""
    # Create two users
    user1_data = {
        "email": f"user1_{uuid.uuid4()}@example.com",
        "password": "password123"
    }
    user2_data = {
        "email": f"user2_{uuid.uuid4()}@example.com",
        "password": "password123"
    }
    
    # Register both users
    user1_response = client.post("/auth/register", json=user1_data)
    user2_response = client.post("/auth/register", json=user2_data)
    user1_id = user1_response.json()["id"]
    user2_id = user2_response.json()["id"]
    
    # Login as user1
    user1_login = client.post("/auth/login", json=user1_data)
    user1_token = user1_login.json()["access_token"]
    user1_headers = {"Authorization": f"Bearer {user1_token}"}
    
    # Create task as user1
    task_data = {"title": "User1 Task"}
    task_response = client.post("/api/tasks/", json=task_data, headers=user1_headers)
    user1_task_id = task_response.json()["id"]
    
    # Login as user2
    user2_login = client.post("/auth/login", json=user2_data)
    user2_token = user2_login.json()["access_token"]
    user2_headers = {"Authorization": f"Bearer {user2_token}"}
    
    # User2 should not be able to access user1's task
    access_response = client.get(f"/api/tasks/{user1_task_id}", headers=user2_headers)
    assert access_response.status_code == 404

def test_filtering_and_sorting():
    """Test filtering and sorting functionality."""
    # Register and login
    user_data = {
        "email": f"filter_{uuid.uuid4()}@example.com",
        "password": "password123"
    }
    register_response = client.post("/auth/register", json=user_data)
    login_response = client.post("/auth/login", json=user_data)
    token = login_response.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}
    
    # Create multiple tasks
    tasks = [
        {"title": "Zebra Task", "description": "Last alphabetically"},
        {"title": "Apple Task", "description": "First alphabetically"},
        {"title": "Middle Task", "description": "Middle alphabetically"}
    ]
    
    for task_data in tasks:
        client.post("/api/tasks/", json=task_data, headers=headers)
    
    # Test filtering
    pending_response = client.get("/api/tasks/?status=pending", headers=headers)
    assert pending_response.status_code == 200
    pending_tasks = pending_response.json()
    assert all(not t["completed"] for t in pending_tasks)
    
    # Test sorting by title
    sorted_response = client.get("/api/tasks/?sort=title", headers=headers)
    assert sorted_response.status_code == 200
    sorted_tasks = sorted_response.json()
    titles = [t["title"] for t in sorted_tasks]
    assert titles == sorted(titles)

def test_error_handling():
    """Test error handling for various scenarios."""
    # Test invalid task creation
    invalid_task = {"title": ""}  # Empty title should fail
    response = client.post("/api/tasks/", json=invalid_task)
    # Should return 401 (no auth) or 422 (validation error)
    assert response.status_code in [401, 422]
    
    # Test accessing non-existent task
    register_data = {
        "email": f"error_{uuid.uuid4()}@example.com",
        "password": "password123"
    }
    client.post("/auth/register", json=register_data)
    login_response = client.post("/auth/login", json=register_data)
    token = login_response.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}
    
    not_found_response = client.get("/api/tasks/99999", headers=headers)
    assert not_found_response.status_code == 404

