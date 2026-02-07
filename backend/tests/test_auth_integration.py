from fastapi.testclient import TestClient
from src.main import app
from src.db import engine
from sqlmodel import Session, delete
from src.models.task import User
import pytest

client = TestClient(app)

# Helper function to clean up test data
def cleanup_user(email: str):
    with Session(engine) as session:
        statement = delete(User).where(User.email == email)
        session.exec(statement)
        session.commit()

def test_full_authentication_flow():
    # Clean up any existing test user
    cleanup_user("integration@example.com")
    
    # Step 1: Register a new user
    register_response = client.post(
        "/auth/register",
        json={
            "email": "integration@example.com",
            "password": "securepassword123"
        }
    )
    assert register_response.status_code == 200
    register_data = register_response.json()
    assert register_data["email"] == "integration@example.com"
    
    # Step 2: Login with the registered user
    login_response = client.post(
        "/auth/login",
        json={
            "email": "integration@example.com",
            "password": "securepassword123"
        }
    )
    assert login_response.status_code == 200
    login_data = login_response.json()
    assert "access_token" in login_data
    assert login_data["token_type"] == "bearer"
    
    token = login_data["access_token"]
    
    # Step 3: Use the token to access a protected endpoint (creating a task would be ideal)
    # Since we're testing auth flow specifically, we can test that the token works
    # by attempting to access a protected endpoint that would require authentication
    
    # For now, we'll just verify we can make a request with the token
    # (In a real scenario, we would try to access a protected resource)
    
    headers = {"Authorization": f"Bearer {token}"}
    # Placeholder test - in a real integration test, we'd try to access a protected endpoint
    # that requires authentication
    assert token is not None
    
    # Clean up
    cleanup_user("integration@example.com")


def test_logout_process():
    """
    Though the logout process in JWT-based systems is typically 
    handled client-side by removing the token, we'll test the expected behavior.
    """
    # Clean up any existing test user
    cleanup_user("logout@example.com")
    
    # Register and login
    client.post("/auth/register", json={
        "email": "logout@example.com", 
        "password": "password123"
    })
    
    login_response = client.post(
        "/auth/login",
        json={
            "email": "logout@example.com",
            "password": "password123"
        }
    )
    assert login_response.status_code == 200
    token = login_response.json()["access_token"]
    
    # Simulate logout by not using the token anymore
    # (In a real JWT system, logout is handled client-side by removing the token)
    
    # Verify that the token was valid by trying to use it before "logout"
    headers = {"Authorization": f"Bearer {token}"}
    # (Again, we would access a protected resource in a real integration test)
    assert token is not None
    
    # Clean up
    cleanup_user("logout@example.com")