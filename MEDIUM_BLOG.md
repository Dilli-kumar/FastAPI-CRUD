# Building a Simple CRUD API with FastAPI and JSON

FastAPI is a modern, fast (high-performance), web framework for building APIs with Python 3.7+ based on standard Python type hints. In this blog post, we'll walk through building a simple Todo CRUD (Create, Read, Update, Delete) application.

## Why FastAPI?

- **Fast**: Very high performance, on par with NodeJS and Go.
- **Fast to code**: Increase the speed to develop features by about 200% to 300%.
- **Fewer bugs**: Reduce about 40% of human (developer) induced errors.
- **Intuitive**: Great editor support. Completion everywhere. Less time debugging.
- **Easy**: Designed to be easy to use and learn. Less time reading docs.
- **Short**: Minimize code duplication. Multiple features from each parameter declaration. Fewer bugs.
- **Robust**: Get production-ready code. With automatic interactive documentation.
- **Standards-based**: Based on (and fully compatible with) the open standards for APIs: OpenAPI and JSON Schema.

---

## Project Structure

Our project is organized as follows:

```text
FastApi/
├── main.py              # Entry point
├── models/
│   └── Todo.py          # Pydantic models
├── routes/
│   └── TodoRoute.py     # API routes
├── db.json              # Local JSON database
└── requirements.txt     # Dependencies
```

---

## 1. Defining the Model

We use Pydantic to define our data models. This ensures data validation and automatic documentation.

```python
from pydantic import BaseModel, Field
from typing import Optional

class Todo(BaseModel):
    title: str = Field(..., min_length=3, max_length=100)
    desc: str = Field(..., min_length=3)
    isComplete: Optional[bool] = False
```

## 2. Setting Up the Routes

Our routes handle the logic for our API endpoints. We use a local `db.json` file for persistence.

```python
from fastapi import APIRouter, status, HTTPException
from models.Todo import Todo
import json

router = APIRouter(prefix="/api/v1", tags=["Todos"])

# Helper functions to load/save from JSON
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
    return {"message": "Todo Created Successfully", "data": new_data}

@router.get("/", status_code=status.HTTP_200_OK)
def getAllTodos():
    return todos
```

## 3. The Main Application

The `main.py` file ties everything together.

```python
from fastapi import FastAPI
from routes.TodoRoute import router as TodoRouter

app = FastAPI(title="CRUD APP")

app.include_router(TodoRouter)

@app.get("/", tags=["Main"])
def indexView():
    return {"message": "Server is Running"}
```

---

## Running the Project

1. Clone the repository: `git clone https://github.com/Dilli-kumar/FastAPI-CRUD.git`
2. Install dependencies: `pip install -r requirements.txt`
3. Run the server: `uvicorn main:app --reload`

Once the server is running, you can access the automatic interactive API documentation at `http://127.0.0.1:8000/docs`.

---

## Conclusion

FastAPI makes it incredibly easy to build powerful APIs with minimal code. By using Pydantic for validation and standard Python types, we get a robust and self-documenting system.

Check out the full source code on GitHub: [FastAPI-CRUD](https://github.com/Dilli-kumar/FastAPI-CRUD)
