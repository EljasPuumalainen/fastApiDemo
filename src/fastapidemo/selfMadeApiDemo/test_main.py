import pytest
from fastapi.testclient import TestClient
from .main import api
from .dbsm import DatabaseManager
client = TestClient(api)

db_manager = DatabaseManager()

def test_get_todos_returns_rows(monkeypatch):
    fake_rows = [
        {"todo_id": 1, "todo_name": "Sports", "todo_description": "gym", "priority": 3},
        {"todo_id": 2, "todo_name": "eat", "todo_description": "food", "priority": 1},
    ]
    monkeypatch.setattr(db_manager, "read", lambda _query: fake_rows)

    resp = client.get("/api/get_todos")

    assert resp.status_code == 200
    assert resp.json() == fake_rows