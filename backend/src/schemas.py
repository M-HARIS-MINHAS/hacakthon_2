from sqlmodel import SQLModel
from pydantic import BaseModel, EmailStr, validator, Field
from typing import Optional
from datetime import datetime

# User schemas
class UserBase(SQLModel):
    email: EmailStr

class UserCreate(UserBase):
    password: str

    @validator('password')
    def validate_password(cls, v):
        if len(v) < 8:
            raise ValueError('Password must be at least 8 characters long')
        return v

class UserRead(UserBase):
    id: str
    is_active: bool
    created_at: datetime
    updated_at: datetime

class UserUpdate(SQLModel):
    email: Optional[EmailStr] = None
    password: Optional[str] = None
    is_active: Optional[bool] = None

    @validator('password')
    def validate_password(cls, v):
        if v is not None and len(v) < 8:
            raise ValueError('Password must be at least 8 characters long')
        return v

class UserLogin(SQLModel):
    email: EmailStr
    password: str

class UserPublic(UserBase):
    id: str
    is_active: bool

# Task schemas
class TaskBase(SQLModel):
    title: str
    description: Optional[str] = None

    @validator('title')
    def validate_title(cls, v):
        if not v or len(v) < 1 or len(v) > 200:
            raise ValueError('Title must be between 1 and 200 characters')
        return v

    @validator('description')
    def validate_description(cls, v):
        if v and len(v) > 1000:
            raise ValueError('Description must be at most 1000 characters')
        return v

class TaskCreate(TaskBase):
    """Request schema for task creation with comprehensive validation (T095)."""
    title: str = Field(..., min_length=1, max_length=200, description="Task title (1-200 characters)")
    description: Optional[str] = Field(None, max_length=1000, description="Optional task description (up to 1000 characters)")

class TaskUpdate(SQLModel):
    """Request schema for task update with comprehensive validation (T095)."""
    title: Optional[str] = Field(None, min_length=1, max_length=200, description="Task title (1-200 characters)")
    description: Optional[str] = Field(None, max_length=1000, description="Optional task description (up to 1000 characters)")
    completed: Optional[bool] = Field(None, description="Task completion status")

    @validator('title')
    def validate_title(cls, v):
        if v and (len(v) < 1 or len(v) > 200):
            raise ValueError('Title must be between 1 and 200 characters')
        return v

    @validator('description')
    def validate_description(cls, v):
        if v and len(v) > 1000:
            raise ValueError('Description must be at most 1000 characters')
        return v

class TaskRead(TaskBase):
    id: int
    user_id: str
    completed: bool
    created_at: datetime
    updated_at: datetime

# Token schemas
class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    user_id: Optional[str] = None