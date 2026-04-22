# Book Library REST API

A simple REST API for managing a personal reading list, built with Flask.

I built this as a learning exercise to get comfortable with REST conventions and HTTP methods. It uses an in-memory store rather than a database, so data resets on restart — extending it to use SQLite or Postgres would be a natural next step.

## Setup

```bash
pip install -r requirements.txt
python app.py
```

Server runs at `http://localhost:5000` by default.

## Endpoints

| Method | Route | Description |
|--------|-------|-------------|
| GET | `/books` | Get all books |
| GET | `/books?read=true` | Filter by read status |
| GET | `/books/<id>` | Get a single book |
| POST | `/books` | Add a new book |
| PUT | `/books/<id>` | Update a book |
| DELETE | `/books/<id>` | Delete a book |

## Example Usage

**Get all books**
```bash
curl http://localhost:5000/books
```

**Add a book**
```bash
curl -X POST http://localhost:5000/books \
  -H "Content-Type: application/json" \
  -d '{"title": "SICP", "author": "Abelson & Sussman", "year": 1996}'
```

**Mark a book as read**
```bash
curl -X PUT http://localhost:5000/books/2 \
  -H "Content-Type: application/json" \
  -d '{"read": true}'
```

**Delete a book**
```bash
curl -X DELETE http://localhost:5000/books/1
```

## Running Tests

```bash
pytest tests/
```

## What I'd add next

- SQLite persistence with SQLAlchemy
- Pagination for the list endpoint
- Search by title/author
- Simple auth so it could actually be deployed
