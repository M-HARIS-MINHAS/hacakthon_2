from sqlmodel import Session, select
from typing import Optional
from ..models.task import User
from ..db import engine
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def get_user_by_id(session: Session, user_id: str) -> Optional[User]:
    """Get a user by their ID."""
    return session.get(User, user_id)

def get_user_by_email(session: Session, email: str) -> Optional[User]:
    """Get a user by their email address."""
    statement = select(User).where(User.email == email)
    return session.exec(statement).first()

def create_user(session: Session, email: str, password: str) -> User:
    """Create a new user with the given email and password."""
    # Hash the password
    password_hash = pwd_context.hash(password)
    
    # Create the user object
    user = User(
        email=email,
        password_hash=password_hash
    )
    
    # Add to session and commit
    session.add(user)
    session.commit()
    session.refresh(user)
    
    return user

def update_user(session: Session, user_id: str, email: Optional[str] = None, password: Optional[str] = None) -> Optional[User]:
    """Update a user's information."""
    user = session.get(User, user_id)
    
    if not user:
        return None
    
    if email is not None:
        user.email = email
    
    if password is not None:
        user.password_hash = pwd_context.hash(password)
    
    session.add(user)
    session.commit()
    session.refresh(user)
    
    return user

def delete_user(session: Session, user_id: str) -> bool:
    """Delete a user by their ID."""
    user = session.get(User, user_id)
    
    if not user:
        return False
    
    session.delete(user)
    session.commit()
    
    return True

def authenticate_user(session: Session, email: str, password: str) -> Optional[User]:
    """Authenticate a user by checking email and password."""
    user = get_user_by_email(session, email)
    
    if not user or not pwd_context.verify(password, user.password_hash):
        return None
    
    return user