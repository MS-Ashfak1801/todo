# pip install fastapi
# pip install uvicorn

from fastapi import FastAPI

app = FastAPI()

todo = []


# Home
@app.get("/")
def home():
    return {"message": "Welcome to To-Do List API"}


# View All Tasks
@app.get("/tasks")
def view_tasks():
    return {"tasks": todo}


# Add Task
@app.post("/add")
def add_task(task: str):
    todo.append(task)
    return {
        "message": "Task Added Successfully",
        "tasks": todo
    }


# Update Task
@app.put("/update/{index}")
def update_task(index: int, task: str):

    if index < 0 or index >= len(todo):
        return {"message": "Invalid Task Number"}

    todo[index] = task

    return {
        "message": "Task Updated Successfully",
        "tasks": todo
    }


# Delete Task
@app.delete("/delete/{index}")
def delete_task(index: int):

    if index < 0 or index >= len(todo):
        return {"message": "Invalid Task Number"}

    deleted = todo.pop(index)

    return {
        "message": f"{deleted} Deleted Successfully",
        "tasks": todo
    }