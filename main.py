from fastapi import FastAPI
import uvicorn

app = FastAPI(
    title="Task Manage API",
    description="A simple API to manage your tasks",
    version="1.0.0"
)

