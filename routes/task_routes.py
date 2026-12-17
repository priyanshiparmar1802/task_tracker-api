from typing import Optional
from fastapi import APIRouter, Query
from model.task_model import Task, TaskStatusUpdate
from controllers.task_controllers import (
    add_task,
    get_tasks,
    get_task,
    update_task_status,
)

router = APIRouter()

@router.post("/tasks", response_model=Task, status_code=201)
def create_task(task: Task):
    return add_task(task)

@router.get("/tasks", response_model=list[Task])
def list_tasks(status: Optional[str] = Query(
    default=None,
    pattern="^(pending|in_pogress|completed)$"
)):
    return get_tasks(status)

@router.get("/tasks/{task_id}", response_model=Task)
def read_task(task_id: int):
    return get_task(task_id)

@router.patch("/tasks/{task_id}/status", response_model=Task)
def patch_task_status(task_id: int, update: TaskStatusUpdate):
    return update_task_status(task_id, update)
