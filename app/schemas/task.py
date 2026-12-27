
from pydantic import BaseModel, ConfigDict


class TaskRead(BaseModel):
    """Схема для чтения задачи."""
    model_config = ConfigDict(from_attributes=True)
    
    id: str
    title: str
    completed: bool = False

class Task(BaseModel):
    id: str
    title: str
    completed: bool = False

class TaskCreate(BaseModel):
    title: str

class TaskUpdate(BaseModel):
    title: str | None = None
    completed: bool | None = None