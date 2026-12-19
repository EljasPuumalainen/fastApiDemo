import pytest
from .main import api, all_todos, Priority
from fastapi.testclient import TestClient
import copy
client = TestClient(api)

@pytest.fixture(autouse=True)
def reset_todos():
    original = copy.deepcopy(all_todos)
    yield 
    all_todos[:] = original

'''------- TESTING CORRECT SITUATIONS -------'''

def test_hello_world():
    resp = client.get("/")
    assert resp.status_code == 200
    assert resp.json() == {
        "message": "Hello world"
    }

def test_get_all_todos():
    resp = client.get("/todos")
    
    assert resp.status_code == 200

    assert resp.json() == [t.model_dump(mode="json") for t in all_todos]

def test_get_todo_by_todo_id():

    resp = client.get("/todos/2")

    assert resp.json() == {"todo_id": 2,
                         "todo_name": "eat",
                         "todo_description": "eat some food",
                         "priority": 1}

def test_get_first_n():
    resp = client.get("/todos", params={"first_n": 3})

    assert resp.status_code == 200

    data = resp.json()
    assert len(data) == 3

def test_get_first_and_second_n():
    resp = client.get("/todos", params={"first_n": 2, "second_n": 4})
    
    assert resp.status_code == 200

    data = resp.json()
    assert len(data) == 2

    assert data == [
    {   "todo_id": 3,
        "todo_name": "study",
        "todo_description": "study fastAPi",
        "priority":1
    },
    {   "todo_id": 4,
        "todo_name": "chill",
        "todo_description": "watch tv",
        "priority":2
    }]

def test_correct_todo_keys():
    correct_keys = {"todo_id", "todo_name", "todo_description", "priority"}

    resp = client.get("/todos")

    data = resp.json()

    for todo in data:
        assert set(todo.keys()) == correct_keys


def test_create_todo():

    payload = {
        "todo_name": "play games",
        "todo_description": "play ratchet and clank 1",
        "priority": Priority.HIGH.value
    }

    resp = client.post("/todos", json=payload)

    assert resp.status_code == 201

    data = resp.json()

    assert data['todo_id'] == 6
    assert data['todo_name'] == "play games"
    assert data['todo_description'] == "play ratchet and clank 1"
    assert data['priority'] == 1

def test_created_todo_appears_in_list():
    payload = {
            "todo_name": "play games",
            "todo_description": "play ratchet and clank 1",
            "priority": Priority.HIGH.value
        }

    created = client.post("/todos", json=(payload)).json()

    todos = client.get("/todos").json()

    assert created in todos
    assert len(todos) == 6

def test_delete_todo():
    deleted = client.delete("todos/2")

    assert deleted.status_code == 200
    assert deleted.json() == {"todo_id": 2,
                         "todo_name": "eat",
                         "todo_description": "eat some food",
                         "priority": 1}


def test_update_todo():

    payload = {
               "todo_name": "changed",
               "todo_description": "changed",
               "priority": 3}
    resp = client.put("/todos/2", json=payload)

    assert resp.status_code == 200

    data = resp.json()

    assert data == {
        "todo_id": 2,
        "todo_name": "changed",
        "todo_description": "changed",
        "priority": 3
    }

def test_deleted_not_in_all_todos():

    deleted = client.delete("/todos/2").json()

    all = client.get("/todos").json()

    assert deleted not in all
    assert len(all) == 4

'''------- TESTING INCORRECT SITUATIONS -------'''

def test_empty_todos():
    all_todos.clear()

    resp = client.get("/todos")

    assert resp.status_code == 200
    assert resp.json() == []

def test_get_todo_by_wrong_id():

    resp = client.get("/todos/999")

    assert resp.status_code == 404

def test_get_todos_by_wrong_params():

    resp1 = client.get("/todos", params={"first_n":99})

    assert resp1.status_code == 400

    resp2 = client.get("/todos", params={"first_n": 3, "second_n": 2})

    assert resp2.status_code == 400

    resp3 = client.get("/todos", params={"second_n":99})
    assert resp3.status_code == 400

    resp4 = client.get("/todos", params={"first_n": 3, "second_n": 99})
    assert resp4.status_code == 400

def test_empty_create_todo():
    payload = {
        "todo_name": "",
        "todo_description": ""
    }
    resp = client.post("/todos", json=payload )

    assert resp.status_code == 422

def test_white_space_create_todo():

    payload = {
            "todo_name": "   ",
            "todo_description": "   "
        }
    resp = client.post("/todos", json=payload )
    
    assert resp.status_code == 422


def test_empty_name_update_todo():
    payload = {
        "todo_name": "",
    }

    resp = client.put("/todos/2", json=payload)

    assert resp.status_code == 422

def test_extra_field_update_todo():
    payload = {"extra": "field"}

    resp = client.put("/todos/5", json=payload)

    assert resp.status_code == 422

def test_update_todo_wrong_id():
    resp = client.put("/todos/999", json={"todo_name": "uusi nimi"})
    assert resp.status_code == 404


def test_wrong_id_delete():

    resp = client.delete("/todos/99")

    assert resp.status_code == 404
