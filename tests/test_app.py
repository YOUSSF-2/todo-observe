import pytest

from app.main import create_app


@pytest.fixture
def client():
    return create_app().test_client()


def test_health_returns_ok(client):
    res = client.get("/health")
    assert res.status_code == 200
    assert res.get_json()["status"] == "ok"


def test_create_and_list_todo(client):
    res = client.post("/todos", json={"title": "write report"})
    assert res.status_code == 201
    assert res.get_json()["title"] == "write report"
    assert len(client.get("/todos").get_json()) == 1


def test_create_todo_without_title_is_rejected(client):
    res = client.post("/todos", json={"title": "  "})
    assert res.status_code == 400


def test_delete_todo(client):
    todo_id = client.post("/todos", json={"title": "x"}).get_json()["id"]
    assert client.delete(f"/todos/{todo_id}").status_code == 204
    assert client.delete(f"/todos/{todo_id}").status_code == 404
