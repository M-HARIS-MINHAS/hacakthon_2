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

def test_register_user():
    # Clean up any existing test user
    cleanup_user("test@example.com")
    
    # Test successful registration
    response = client.post(
        "/auth/register",
        json={"email": "test@example.com", "password": "testpassword123"}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["email"] == "test@example.com"
    assert "id" in data
    
    # Clean up
    cleanup_user("test@example.com")


def test_register_user_duplicate_email():
    # Clean up any existing test user
    cleanup_user("duplicate@example.com")
    
    # Register first user
    client.post(
        "/auth/register",
        json={"email": "duplicate@example.com", "password": "testpassword123"}
    )
    
    # Attempt to register user with same email
    response = client.post(
        "/auth/register",
        json={"email": "duplicate@example.com", "password": "testpassword123"}
    )
    assert response.status_code == 400
    assert "Email already registered" in response.json()["detail"]
    
    # Clean up
    cleanup_user("duplicate@example.com")


def test_login_user():
    # Clean up any existing test user
    cleanup_user("login@example.com")
    
    # Register user first
    client.post(
        "/auth/register",
        json={"email": "login@example.com", "password": "testpassword123"}
    )
    
    # Test login with valid credentials
    response = client.post(
        "/auth/login",
        json={"email": "login@example.com", "password": "testpassword123"}
    )
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"
    
    # Clean up
    cleanup_user("login@example.com")


def test_login_user_invalid_credentials():
    # Clean up any existing test user
    cleanup_user("invalid@example.com")
    
    # Register user first
    client.post(
        "/auth/register",
        json={"email": "invalid@example.com", "password": "testpassword123"}
    )
    
    # Test login with invalid password
    response = client.post(
        "/auth/login",
        json={"email": "invalid@example.com", "password": "wrongpassword"}
    )
    assert response.status_code == 401
    
    # Test login with non-existent email
    response = client.post(
        "/auth/login",
        json={"email": "nonexistent@example.com", "password": "testpassword123"}
    )
    assert response.status_code == 401
    
    # Clean up
    cleanup_user("invalid@example.com")