from fastapi import HTTPException
from model.task_model import Task, TaskStatusUpdate

# In-memory storage (no database)
tasks = []

def add_task(task: Task):
    if any(existing.task_id == task.task_id for existing in tasks):
        raise HTTPException(status_code=400, detail="Task ID already exists")
    tasks.append(task)
    return task

def get_tasks(status: str | None = None):
    if status is None:
        return tasks
    return [task for task in tasks if task.status == status]

def get_task(task_id: int):
    for task in tasks:
        if task.task_id == task_id:
            return task
    raise HTTPException(status_code=404, detail="Task not found")

def update_task_status(task_id: int, update: TaskStatusUpdate):
    task = get_task(task_id)
    task.status = update.status
    return task
