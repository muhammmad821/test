from pydantic import BaseModel
from enum import Enum

#status of task
class TaskStatus(str, Enum):
    pending = "pending"
    in_progress = "in_progress"
    completed = "completed"

#description of task
class TaskCreate(BaseModel):
    title: str
    description: str | None = None

# update the task
class TaskUpdate(BaseModel):
    title: str | None = None
    description: str | None = None
    status: TaskStatus | None = None

#read the task
class TaskRead(BaseModel):
    id: int
    title: str
    description: str | None
    status: TaskStatus

    class Config:
        from_attributes = True
    

#  schemas for Signup Token response
class UserCreate(BaseModel):
    email: str
    password: str

#  schemas for login Token respone
class UserLogin(BaseModel):
    email: str
    password: str

# schema of responsebody of token 
class Token(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str