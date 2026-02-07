"""
Contract tests for API endpoints (T110).
These tests verify that the API implementation matches the OpenAPI specification.
"""
import pytest
from fastapi.testclient import TestClient
from backend.src.main import app
import json

client = TestClient(app)

def test_task_list_contract():
    """Test that task list endpoint matches OpenAPI spec."""
    # This would require authentication in a real scenario
    # For contract testing, we verify the response structure
    response = client.get("/api/tasks/")
    
    # Contract: Should return 401 without auth, or 200 with auth
    assert response.status_code in [200, 401]
    
    if response.status_code == 200:
        data = response.json()
        # Contract: Should return a list
        assert isinstance(data, list)
        # Contract: Each item should have required fields
        if len(data) > 0:
            task = data[0]
            assert "id" in task
            assert "user_id" in task
            assert "title" in task
            assert "completed" in task
            assert "created_at" in task
            assert "updated_at" in task

def test_task_create_contract():
    """Test that task creation endpoint matches OpenAPI spec."""
    task_data = {
        "title": "Test Task",
        "description": "Test Description"
    }
    
    response = client.post("/api/tasks/", json=task_data)
    
    # Contract: Should return 401 without auth, or 201 with auth
    assert response.status_code in [201, 401]
    
    if response.status_code == 201:
        data = response.json()
        # Contract: Should return task with all required fields
        assert "id" in data
        assert "user_id" in data
        assert "title" in data
        assert data["title"] == "Test Task"
        assert "completed" in data
        assert "created_at" in data
        assert "updated_at" in data

def test_task_update_contract():
    """Test that task update endpoint matches OpenAPI spec."""
    task_data = {
        "title": "Updated Task",
        "description": "Updated Description"
    }
    
    response = client.put("/api/tasks/1", json=task_data)
    
    # Contract: Should return 401 without auth, 404 if not found, or 200 if updated
    assert response.status_code in [200, 401, 404]
    
    if response.status_code == 200:
        data = response.json()
        # Contract: Should return updated task
        assert "id" in data
        assert "title" in data
        assert data["title"] == "Updated Task"

def test_task_delete_contract():
    """Test that task deletion endpoint matches OpenAPI spec."""
    response = client.delete("/api/tasks/1")
    
    # Contract: Should return 401 without auth, 404 if not found, or 200/204 if deleted
    assert response.status_code in [200, 204, 401, 404]

def test_task_complete_contract():
    """Test that task completion toggle endpoint matches OpenAPI spec."""
    response = client.patch("/api/tasks/1/complete")
    
    # Contract: Should return 401 without auth, 404 if not found, or 200 if toggled
    assert response.status_code in [200, 401, 404]
    
    if response.status_code == 200:
        data = response.json()
        # Contract: Should return task with updated completed status
        assert "id" in data
        assert "completed" in data
        assert isinstance(data["completed"], bool)

def test_health_check_contract():
    """Test that health check endpoint matches expected contract."""
    response = client.get("/health")
    
    # Contract: Should always return 200
    assert response.status_code == 200
    
    data = response.json()
    # Contract: Should return status information
    assert "status" in data
    assert "timestamp" in data
    assert "database" in data

def test_api_documentation_available():
    """Test that API documentation is available (T097)."""
    # FastAPI automatically generates OpenAPI docs
    response = client.get("/docs")
    assert response.status_code == 200
    
    # OpenAPI JSON schema
    response = client.get("/openapi.json")
    assert response.status_code == 200
    schema = response.json()
    assert "openapi" in schema
    assert "paths" in schema
    assert "components" in schema

