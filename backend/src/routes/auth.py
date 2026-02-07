from fastapi import APIRouter, Depends, HTTPException, status, Request
from sqlmodel import Session, select
from typing import Optional
from ..schemas import UserCreate, UserRead, UserLogin
from ..models.task import User
from ..db import engine
from ..repository.user_repository import create_user, authenticate_user
from ..middleware.auth import create_access_token
from datetime import timedelta
from ..middleware.auth import ACCESS_TOKEN_EXPIRE_MINUTES
from ..logging.auth_logger import log_auth_event

router = APIRouter()

@router.post("/register")
def register_user(request: Request, user: UserCreate):
    """Register a new user. Rate limiting handled by middleware (T096)."""
    """Register a new user."""
    with Session(engine) as session:
        # Check if user already exists
        existing_user = session.exec(
            select(User).where(User.email == user.email)
        ).first()

        if existing_user:
            log_auth_event("registration", email=user.email, details={"result": "failure", "reason": "email_exists"})
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already registered"
            )

        # Create the user
        db_user = create_user(session, user.email, user.password)

        # Create access token for auto-login
        access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
        access_token = create_access_token(
            data={"sub": db_user.id}, expires_delta=access_token_expires
        )

        log_auth_event("registration", user_id=db_user.id, email=db_user.email, details={"result": "success"})

        return {
            "access_token": access_token,
            "token_type": "bearer",
            "user_id": db_user.id,
            "email": db_user.email
        }

@router.post("/login")
def login_user(request: Request, user_credentials: UserLogin):
    """Login a user. Rate limiting handled by middleware (T096, T108)."""
    """Login a user and return an access token."""
    with Session(engine) as session:
        user = authenticate_user(session, user_credentials.email, user_credentials.password)

        if not user:
            # Monitoring and alerting for authentication failures (T108)
            log_auth_event("login", email=user_credentials.email, details={
                "result": "failure", 
                "reason": "invalid_credentials",
                "alert": "authentication_failure",
                "ip_address": get_remote_address(request)
            })
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Incorrect email or password",
                headers={"WWW-Authenticate": "Bearer"},
            )

        # Create access token
        access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
        access_token = create_access_token(
            data={"sub": user.id}, expires_delta=access_token_expires
        )

        log_auth_event("login", user_id=user.id, email=user.email, details={"result": "success"})

        return {
            "access_token": access_token, 
            "token_type": "bearer",
            "user_id": user.id,
            "email": user.email
        }

@router.post("/logout")
def logout_user():
    """Logout a user (client-side token removal)."""
    # In a stateless JWT system, logout is handled on the client side
    # by removing the token from storage. This endpoint can be used
    # to perform any server-side cleanup if needed.

    log_auth_event("logout", details={"result": "success"})

    return {"message": "Successfully logged out"}