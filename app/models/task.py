from sqlalchemy import Column, Integer, String, ForeignKey
from ..database import Base


class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True)

    title = Column(String, nullable=False)

    description = Column(String, nullable=True)

    status = Column(String, default="pending")

    user_id = Column(Integer, ForeignKey("users.id"))
    
    
    #this is task file