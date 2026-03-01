from fastapi import APIRouter, status, HTTPException
from models.Todo import Todo
import json

router = APIRouter(prefix="/api/v1", tags=["Todos"])

def load_file():
    try:
        with open("db.json", "r") as file:
            return json.load(file)
    except:
        return []

todos = load_file()

def save_file():
    with open("db.json", "w") as file:
        json.dump(todos, file, indent=4)

@router.post("/create", status_code=status.HTTP_201_CREATED)
def createView(data: Todo):
    new_data = data.dict()
    new_data["id"] = len(todos) + 1
    todos.append(new_data)
    save_file()
    return {
        "message": "Todo Created Successfully",
        "data": new_data
    }

@router.get("/", status_code=status.HTTP_200_OK)
def getAllTodos():
    return todos

@router.get("/{id}", status_code=status.HTTP_200_OK)
def getTodoById(id: int):
    for todo in todos:
        if todo["id"] == id:
            return todo
    raise HTTPException(status_code=404, detail="Todo Not Found")