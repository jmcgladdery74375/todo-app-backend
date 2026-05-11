from uuid import UUID

import pytest
from fastapi.testclient import TestClient

from app.main import Todo, app, todos

client = TestClient(app)


@pytest.fixture
def set_up_todos(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setitem(
        todos,
        UUID("019e1818-55c8-706a-8c86-e105efa9893b"),
        Todo(
            id=UUID("019e1818-55c8-706a-8c86-e105efa9893b"),
            description="Do something",
        ),
    )
    monkeypatch.setitem(
        todos,
        UUID("019e1818-5a5a-77b1-bbe5-7041986e08ec"),
        Todo(
            id=UUID("019e1818-5a5a-77b1-bbe5-7041986e08ec"),
            description="Go pet dogs",
        ),
    )
    monkeypatch.setitem(
        todos,
        UUID("019e1818-602f-73b6-8ee5-8f59d1dcf09a"),
        Todo(
            id=UUID("019e1818-602f-73b6-8ee5-8f59d1dcf09a"),
            description="Write unit tests",
            completed=True,
        ),
    )


def test_read_todos(set_up_todos: None) -> None:
    response = client.get("/todos/")
    todos = response.json()

    assert response.status_code == 200
    assert len(todos) == 3

    assert todos[0] == {
        "id": "019e1818-55c8-706a-8c86-e105efa9893b",
        "description": "Do something",
        "completed": False,
    }

    assert todos[1] == {
        "id": "019e1818-5a5a-77b1-bbe5-7041986e08ec",
        "description": "Go pet dogs",
        "completed": False,
    }

    assert todos[2] == {
        "id": "019e1818-602f-73b6-8ee5-8f59d1dcf09a",
        "description": "Write unit tests",
        "completed": True,
    }


def test_create_todo() -> None:
    response = client.post("/todos/", json={"description": "Foo the bar"})
    result = response.json()
    assert response.status_code == 201
    assert UUID(result["id"])


def test_read_todo(set_up_todos: None) -> None:
    response = client.get("/todos/019e1818-5a5a-77b1-bbe5-7041986e08ec")
    todo = response.json()
    assert response.status_code == 200
    assert todo == {
        "id": "019e1818-5a5a-77b1-bbe5-7041986e08ec",
        "description": "Go pet dogs",
        "completed": False,
    }


def test_update_todo(set_up_todos: None) -> None:
    response = client.patch(
        "/todos/019e1818-5a5a-77b1-bbe5-7041986e08ec", json={"completed": True}
    )
    assert response.status_code == 204


def test_delete_todo(set_up_todos: None) -> None:
    response = client.delete("/todos/019e1818-5a5a-77b1-bbe5-7041986e08ec")
    assert response.status_code == 204
