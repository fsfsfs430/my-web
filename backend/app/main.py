from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI()

class Project(BaseModel):
    id: str
    name: str
    description: str

projects: List[Project] = [
    Project(id="1", name="Project 1", description="This is the first project."),
    Project(id="2", name="Project 2", description="This is the second project."),
]

@app.get("/")
def read_root():
    return {"message": "Welcome to FluxVid Studio"}

@app.get("/projects", response_model=List[Project])
def get_projects():
    return projects

@app.post("/projects", status_code=201)
def create_project(project: Project):
    projects.append(project)
    return {"message": "Project created"}
