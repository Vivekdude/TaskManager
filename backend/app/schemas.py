from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional


# User schemas
class UserCreate(BaseModel):
    email: EmailStr
    password: str
    full_name: Optional[str] = None


class UserResponse(BaseModel):
    id: int
    email: str
    full_name: Optional[str]
    avatar_url: Optional[str]
    created_at: datetime

    class Config:
        from_attributes = True


class Token(BaseModel):
    access_token: str
    token_type: str


# Label schemas
class LabelCreate(BaseModel):
    name: str
    color: str = "#6366f1"


class LabelResponse(BaseModel):
    id: int
    name: str
    color: str

    class Config:
        from_attributes = True


# Comment schemas
class CommentCreate(BaseModel):
    content: str


class CommentResponse(BaseModel):
    id: int
    content: str
    author: UserResponse
    created_at: datetime

    class Config:
        from_attributes = True


# Task schemas
class TaskCreate(BaseModel):
    title: str
    description: Optional[str] = None
    priority: str = "medium"
    due_date: Optional[datetime] = None
    board_id: int


class TaskUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    priority: Optional[str] = None
    due_date: Optional[datetime] = None
    board_id: Optional[int] = None
    position: Optional[int] = None


class TaskResponse(BaseModel):
    id: int
    title: str
    description: Optional[str]
    position: int
    priority: str
    due_date: Optional[datetime]
    board_id: int
    assignees: list[UserResponse] = []
    labels: list[LabelResponse] = []
    created_at: datetime

    class Config:
        from_attributes = True


# Board schemas
class BoardCreate(BaseModel):
    name: str
    project_id: int


class BoardUpdate(BaseModel):
    name: Optional[str] = None
    position: Optional[int] = None


class BoardResponse(BaseModel):
    id: int
    name: str
    position: int
    project_id: int
    tasks: list[TaskResponse] = []

    class Config:
        from_attributes = True


# Project schemas
class ProjectCreate(BaseModel):
    name: str
    description: Optional[str] = None


class ProjectResponse(BaseModel):
    id: int
    name: str
    description: Optional[str]
    owner: UserResponse
    members: list[UserResponse] = []
    created_at: datetime

    class Config:
        from_attributes = True


class ProjectWithBoards(ProjectResponse):
    boards: list[BoardResponse] = []
