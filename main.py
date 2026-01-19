from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List

app = FastAPI()

class TodoCreate(BaseModel):
    title: str
    status: str

class Todo(TodoCreate):
    id: int

todos: List[Todo] = []
current_id = 1  

@app.post("/todos")
def create_todo(todo: TodoCreate):
    global current_id

    new_todo = Todo(
        id=current_id,
        title=todo.title,
        status=todo.status
    )

    todos.append(new_todo)
    current_id += 1  
    return {"message": "Todo created successfully", "todo": new_todo}


@app.get("/todos")
def get_all_todos():
    return todos


@app.put("/todos/{todo_id}")
def update_todo(todo_id: int, updated_todo: TodoCreate):
    for i in range(len(todos)):
        if todos[i].id == todo_id:
            todos[i].title = updated_todo.title
            todos[i].status = updated_todo.status
            return {"message": "Todo updated successfully", "todo": todos[i]}

    raise HTTPException(status_code=404, detail="Todo not found")


@app.delete("/todos/{todo_id}")
def delete_todo(todo_id: int):
    for i in range(len(todos)):
        if todos[i].id == todo_id:
            deleted = todos.pop(i)
            return {"message": "Todo deleted successfully", "todo": deleted}

    raise HTTPException(status_code=404, detail="Todo not found")
