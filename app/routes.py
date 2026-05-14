from fastapi import APIRouter, HTTPException, Depends, Request
from sqlalchemy.orm import Session
from .database import get_db
from . import crud as db
from .schemas import (
    TaskCreate,
    TaskUpdate,
    UserCreate,
    UserLogin,
    Token
)
from .auth import create_access_token, create_refresh_token
from .auth import verify_password
from .models.user import User
from .auth import get_current_user


router = APIRouter()

#signup routes
@router.post("/signup", response_model=Token)
def signup(user: UserCreate, db_session: Session = Depends(get_db)):

    new_user = db.create_user(
        db_session,
        user.email,
        user.password
    )
    

    access_token = create_access_token(
        data={"user_id": new_user.id}
    )

    refresh_token = create_refresh_token(
        data={"user_id": new_user.id}
    )

    return {
        "access_token": access_token,
        "refresh_token": refresh_token,
        "token_type": "bearer"
    }

#login routes
@router.post("/login", response_model=Token)
def login(user: UserLogin, db_session: Session = Depends(get_db)):

    # Find user in database
    db_user = db_session.query(User).filter(User.email == user.email).first()

    # If user does not exist
    if not db_user:
        raise HTTPException(status_code=400, detail="user not found")

    # Check password
    if not verify_password(user.password, db_user.hashed_password):
        raise HTTPException(status_code=400, detail="wrong password")

    # Create tokens
    access_token = create_access_token(
        data={"user_id": db_user.id}
    )

    refresh_token = create_refresh_token(
        data={"user_id": db_user.id}
    )

    # Return tokens
    return {
        "access_token": access_token,
        "refresh_token": refresh_token,
        "token_type": "bearer"
    }




#routes for task
@router.post("/tasks")
def create(
    task: TaskCreate,
    db_session: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return db.create_task(
        db_session,
        task,
        current_user.id
    )



@router.get("/tasks")
def read_all(
    db_session: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return db.get_tasks(db_session, current_user.id)


@router.get("/tasks/{task_id}")
def read_one(
    task_id: int,
    db_session: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    task = db.get_task(
        db_session,
        task_id,
        current_user.id
    )

    if not task:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return task


@router.put("/tasks/{task_id}")
def update(
    task_id: int,
    task: TaskUpdate,
    db_session: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    updated = db.update_task(db_session, task_id, task, current_user.id)

    if not updated:
        raise HTTPException(status_code=404, detail="Task not found")

    return updated



@router.delete("/tasks/{task_id}")
def delete(
    task_id: int,
    db_session: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    deleted = db.delete_task(db_session, task_id, current_user.id)

    if not deleted:
        raise HTTPException(status_code=404, detail="Task not found")

    return {"deleted": "Task deleted"}

