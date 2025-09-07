from sqlalchemy import Column, Integer, String, Boolean, ForeignKey, DateTime, func
from sqlalchemy.orm import relationship
from .database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True, nullable=False)
    password = Column(String, nullable=False) 
   
    # Borra tareas en cascada si se elimina el user
    tasks = relationship("Task", back_populates="owner", cascade="all, delete-orphan", passive_deletes=True )

    def __repr__(self) -> str:
        return f"User id={self.id} username={self.username}"

class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False, index=True)
    description = Column(String, nullable=True)
    status = Column(Boolean, default=False, nullable=False)  
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    owner_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), index=True, nullable=False)

    owner = relationship("User", back_populates="tasks")

    def __repr__(self) -> str:
        return f"Task id={self.id} title={self.title!r} owner_id={self.owner_id}"
