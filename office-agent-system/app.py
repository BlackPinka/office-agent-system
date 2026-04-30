from fastapi import FastAPI
from pydantic import BaseModel

from core.workflow import OfficeWorkflow

app = FastAPI()

workflow = OfficeWorkflow()


class TaskRequest(BaseModel):
    text: str
    type: str = ""
    content: str = ""
    user: str = "admin"
    users: list = []
    file: str = ""


@app.get("/")
def home():
    return {
        "message": "办公自动化Agent系统运行中"
    }


@app.post("/task")
def execute_task(task: TaskRequest):

    result = workflow.process(task.dict())

    return result
