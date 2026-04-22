import pytest
import json
from app import app, books, next_id


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client

    # reset state after each test so tests don't bleed into each other
    books.clear()
    books.extend([
        {"id": 1, "title": "The Pragmatic Programmer", "author": "David Thomas", "year": 1999, "read": True},
        {"id": 2, "title": "Clean Code", "author": "Robert C. Martin", "year": 2008, "read": False},
        {"id": 3, "title": "Designing Data-Intensive Applications", "author": "Martin Kleppmann", "year": 2017, "read": True},
    ])


def test_get_all_books(client):
    res = client.get("/books")
    assert res.status_code == 200
    data = json.loads(res.data)
    assert len(data) == 3


def test_get_single_book(client):
    res = client.get("/books/1")
    assert res.status_code == 200
    data = json.loads(res.data)
    assert data["title"] == "The Pragmatic Programmer"


def test_get_missing_book(client):
    res = client.get("/books/999")
    assert res.status_code == 404


def test_filter_by_read_status(client):
    res = client.get("/books?read=true")
    data = json.loads(res.data)
    assert all(b["read"] for b in data)


def test_add_book(client):
    new_book = {"title": "SICP", "author": "Abelson & Sussman", "year": 1996}
    res = client.post("/books", json=new_book)
    assert res.status_code == 201
    data = json.loads(res.data)
    assert data["title"] == "SICP"
    assert data["read"] == False  # should default to unread


def test_add_book_missing_fields(client):
    res = client.post("/books", json={"title": "Incomplete"})
    assert res.status_code == 400


def test_update_book(client):
    res = client.put("/books/2", json={"read": True})
    assert res.status_code == 200
    data = json.loads(res.data)
    assert data["read"] == True


def test_update_missing_book(client):
    res = client.put("/books/999", json={"read": True})
    assert res.status_code == 404


def test_delete_book(client):
    res = client.delete("/books/1")
    assert res.status_code == 200
    # confirm it's actually gone
    res = client.get("/books/1")
    assert res.status_code == 404


def test_delete_missing_book(client):
    res = client.delete("/books/999")
    assert res.status_code == 404
