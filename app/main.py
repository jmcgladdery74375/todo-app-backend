from uuid import UUID, uuid7

from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

foo


class Todo(BaseModel):
    id: UUID
    description: str
    completed: bool = False


class CreateTodoInput(BaseModel):
    description: str
    completed: bool = False


class CreateTodoResponse(BaseModel):
    id: UUID


class UpdateTodoInput(BaseModel):
    description: str | None = None
    completed: bool | None = None


todos: dict[UUID, Todo] = {}

app = FastAPI()


@app.get("/todos/")
async def read_todos() -> list[Todo]:
    return list(todos.values())


@app.post("/todos/", status_code=status.HTTP_201_CREATED)
async def create_todo(input: CreateTodoInput) -> CreateTodoResponse:
    id = uuid7()
    todos[id] = Todo(id=id, description=input.description, completed=input.completed)
    return CreateTodoResponse(id=id)


@app.get("/todos/{id}", responses={404: {"description": "Todo not found"}})
async def read_todo(id: UUID) -> Todo:
    if id not in todos:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
    return todos[id]


@app.patch(
    "/todos/{id}",
    status_code=status.HTTP_204_NO_CONTENT,
    responses={404: {"description": "Todo not found"}},
)
async def update_todo(id: UUID, input: UpdateTodoInput) -> None:
    if id not in todos:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)

    old = todos[id]
    new = Todo(
        id=id,
        description=input.description or old.description,
        completed=input.completed or old.completed,
    )
    todos[id] = new


@app.delete(
    "/todos/{id}",
    status_code=status.HTTP_204_NO_CONTENT,
    responses={404: {"description": "Todo not found"}},
)
async def delete_todo(id: UUID) -> None:
    if id not in todos:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
    del todos[id]
