from fastapi import FastAPI
from routes.task_routes import router as task_router

app = FastAPI(title="Task Tracker API")

app.include_router(task_router)

@app.get("/")
def home():
    return {"message": "Task Tracker API is running"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}