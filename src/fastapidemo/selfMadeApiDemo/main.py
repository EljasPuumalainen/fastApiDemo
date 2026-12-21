from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from typing import List, Optional
from pydantic import BaseModel, Field
from enum import IntEnum
from sqlalchemy.exc import IntegrityError, OperationalError, SQLAlchemyError
from .queries import create_table, insert_into
from .dbsm import DatabaseManager

db_manager = DatabaseManager()
db_manager.init_db(create_table, insert_into)

api = FastAPI(root_path="/selfMadeApiDemo", openapi_url="/openapi.json")


class TodoBaseModel(BaseModel):
    name: str = Field(..., min_length=3, max_length=512, description="Todo name")
    description: str = Field(..., min_length=3, max_length=512, description="Todo description")

#class Todo(TodoBaseModel):
#    todo_id: int = Field(..., description="Todo identifier")

class TodoUpdate(BaseModel):
    name: Optional[str] = Field(..., min_length=3, max_length=512, description="Todo name")
    description: Optional[str] = Field(..., min_length=3, max_length=512, description="Todo description")

class TodoCreate(TodoBaseModel):
    pass


@api.get('/api/get_todos', response_model=List[TodoBaseModel])
def get_todos():
    query = """SELECT * FROM todos;"""

    result = db_manager.read(query)
    if result:
        return result
    else:
        return []

@api.post('/api/post_todo', response_model=TodoCreate)
def add_todo(todo: TodoCreate):

    query = """
    INSERT INTO todos (name, description)
    VALUES (:name, :description)
    """

    db_manager.write(query, {"name": todo.name, "description": todo.description})

    return todo


@api.delete('/api/delete_todo/{todo_id}')
def delete_todo(todo_id: int):
    query = f"""
        DELETE FROM todos
        WHERE todo_id = :todo_id
        RETURNING todo_id;
    """

    result = db_manager.delete(query, {"todo_id": todo_id})
    if result:
        return result
    else:
        raise HTTPException(status_code=404, detail="Todo not found")

@api.put('/api/update_todo/{todo_id}')
def update_todo(todo_id: int, updated_todo: TodoUpdate):
    query = """
    UPDATE todos
    SET name = :name,
    description = :description
    WHERE todo_id = :todo_id
    RETURNING todo_id, name, description
    """

    db_manager.update(query, {"todo_id": todo_id, 
                                        "name": updated_todo.name, 
                                       "description": updated_todo.description})

    return {"todo_id": todo_id,
            "updated_name": updated_todo.name,
            "uptaded_description": updated_todo.description} 

