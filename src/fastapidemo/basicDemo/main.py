from typing import List, Optional
from enum import IntEnum
from pydantic import BaseModel, Field, ConfigDict

from fastapi import FastAPI, HTTPException, Query

api = FastAPI(root_path="/basicDemo", openapi_url="/openapi.json")

class Priority(IntEnum):
    LOW=3
    MEDIUM=2
    HIGH=1

class TodoBase(BaseModel):
    todo_name: str = Field(..., min_length=3, max_length=512, description="Name of todo")
    todo_description: str = Field(..., description='Description of todo')
    priority: Priority = Field(default=Priority.LOW, description='Priority of todo')

class TodoCreate(TodoBase):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")
    


class Todo(TodoBase):
    todo_id: int = Field(..., description='Unique identifier of the todo')

class TodoUpdate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")
    todo_name: Optional[str] = Field(None, min_length=3, max_length=512, description="Name of todo")
    todo_description: Optional[str] = Field(None, description='Description of todo')
    priority: Optional[Priority] = Field(None, description='Priority of todo')



all_todos = [
    Todo(todo_id=1, todo_name='Sports', todo_description='go to the gym', priority=Priority.LOW),
    Todo(todo_id=2, todo_name='eat', todo_description='eat some food', priority=Priority.HIGH),
    Todo(todo_id=3, todo_name='study', todo_description='study fastAPi', priority=Priority.HIGH),
    Todo(todo_id=4, todo_name='chill', todo_description='watch tv', priority=Priority.MEDIUM),
    Todo(todo_id=5, todo_name='sleep', todo_description='go to bed', priority=Priority.HIGH),
]


@api.get('/')
def index():
    return {"message": "Hello world"}


@api.get('/todos/{todo_id}', response_model=Todo) #Path parameter
def get_todo(todo_id: int):
    for todo in all_todos:
        if todo.todo_id == todo_id:
            return todo
        
    raise HTTPException(status_code=404, detail=f"Todo id {todo_id} not found")

@api.get('/todos', response_model=List[Todo]) #Query parameter http://localhost:port/todos/?first_n=3
def get_todos(
    first_n: Optional[int] = Query(None, ge=0),
    second_n: Optional[int] = Query(None, ge=0)
    ):
    
            
    if first_n is not None and second_n is not None:
        if second_n < first_n :
            raise HTTPException(status_code=400, detail="second_n cannot be smaller than first_n")
        if second_n > len(all_todos):
            raise HTTPException(status_code=400, detail="second_n cannot be bigger than length of todos")
        return all_todos[first_n:second_n]
    elif first_n is not None and second_n is None:
        if first_n > len(all_todos):
            raise HTTPException(status_code=400, detail="first_n cannot be bigger than length of todos")
        return all_todos[:first_n]
    elif first_n is None and second_n is not None:
        raise HTTPException(status_code=400, detail="second_n requires first_n")
    else: 
        return all_todos
    
@api.post('/todos', response_model=Todo, status_code=201)
def create_todo(todo: TodoCreate):

    new_todo_id=max((t.todo_id for t in all_todos), default=0) + 1
    
    new_todo = Todo(todo_id = new_todo_id,
        todo_name =todo.todo_name,
        todo_description= todo.todo_description,
        priority= todo.priority
    )
    

    all_todos.append(new_todo)

    return new_todo

@api.put('/todos/{todo_id}', response_model=Todo)
def update_todo(todo_id: int, updated_todo: TodoUpdate ):
    for todo in all_todos:
        if todo.todo_id == todo_id:
            changes = updated_todo.model_dump(exclude_unset=True, exclude_none=True)
            for field, value in changes.items():
                setattr(todo, field, value)
            return todo
        
    raise HTTPException(status_code=404, detail=f"Todo id: {todo_id} not found")

@api.delete('/todos/{todo_id}', response_model=Todo)
def delete_todo(todo_id: int):
    for index, todo in enumerate(all_todos):
        if todo.todo_id == todo_id:
            removed = all_todos.pop(index)
            return removed

        
    raise HTTPException(status_code=404, detail=f"Todo id: {todo_id} not found")