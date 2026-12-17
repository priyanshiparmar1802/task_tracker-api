from typing import Literal
from pydantic import BaseModel

TaskStatus = Literal["pending", "in_pogress", "completed"]

class Task(BaseModel):
    task_id: int
    title: str
    description: str
    status: TaskStatus

class TaskStatusUpdate(BaseModel):
    status: TaskStatus
