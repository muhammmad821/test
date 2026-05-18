from sqlite3 import IntegrityError

from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from .models.task import Task
from .models.user import User
from .auth import hash_password

#save new user indide database
def create_user(db: Session, email: str, password: str):

    # Step 1: quick check
    existing_user = db.query(User).filter(User.email == email).first()
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="User already exists"
        )

    try:
        hashed = hash_password(password)

        new_user = User(
            email=email,
            hashed_password=hashed
        )

        db.add(new_user)
        db.commit()
        db.refresh(new_user)

        return new_user
#n/////
    except IntegrityError:
        # Step 2: final DB safety net
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="User already exists"
        )

    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Something went wrong"
        )





# create 
def create_task(db: Session, task, user_id: int):

    new_task = Task(
        title=task.title,
        description=task.description,
        status="pending",
        user_id=user_id
    )

    db.add(new_task)

    db.commit()

    db.refresh(new_task)

    return new_task

# READ ALL
def get_tasks(db: Session, user_id: int):
    return db.query(Task).filter(Task.user_id == user_id).all()


# READ ONE
def get_task(db: Session, task_id: int, user_id: int):
    return db.query(Task).filter(
        Task.id == task_id,
        Task.user_id == user_id
    ).first()
    


# UPDATE
def update_task(
    db: Session,
    task_id: int,
    data,
    user_id: int
):
    task = db.query(Task).filter(
        Task.id == task_id,
        Task.user_id == user_id
    ).first()

    if not task:
        return None
    
    if data.title:
        task.title = data.title
        
    if data.description:
        task.description = data.description

    if data.status:
        task.status = data.status.value
    
    db.commit()
    db.refresh(task)

    return task

# DELETE
def delete_task(db: Session, task_id: int, user_id: int):
    task = db.query(Task).filter(
        Task.id == task_id,
        Task.user_id == user_id
    ).first()

    if not task:
        return None

    db.delete(task)
    db.commit()

    return True
