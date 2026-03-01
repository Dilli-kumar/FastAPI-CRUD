# FastAPI CRUD APP

This is a simple FastAPI application with CRUD operations for a Todo list.

## Project Structure

- `main.py`: Entry point of the application.
- `routes/`: Contains API endpoint routers.
- `models/`: Contains Pydantic models.
- `db.json`: Local JSON database (ignored by git).

## Setup

1.  Create a virtual environment:
    ```bash
    python -m venv venv
    ```
2.  Activate the virtual environment:
    - Windows: `.\venv\Scripts\activate`
    - Linux/Mac: `source venv/bin/activate`
3.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```
4.  Run the application:
    ```bash
    uvicorn main:app --reload
    ```

## API Endpoints

- `GET /`: Health check endpoint.
- `/todos/`: CRUD endpoints for Todo list.
