from flask import Flask, jsonify, request, abort

app = Flask(__name__)

# In-memory store — obviously you'd swap this for a real DB in production
books = [
    {"id": 1, "title": "The Pragmatic Programmer", "author": "David Thomas", "year": 1999, "read": True},
    {"id": 2, "title": "Clean Code", "author": "Robert C. Martin", "year": 2008, "read": False},
    {"id": 3, "title": "Designing Data-Intensive Applications", "author": "Martin Kleppmann", "year": 2017, "read": True},
]

next_id = 4  # simple counter, good enough for now


def find_book(book_id):
    return next((b for b in books if b["id"] == book_id), None)


# --- Routes ---

@app.route("/books", methods=["GET"])
def get_books():
    """Return all books, with optional filtering by read status."""
    read_filter = request.args.get("read")

    if read_filter is not None:
        # accept ?read=true or ?read=false
        want_read = read_filter.lower() == "true"
        result = [b for b in books if b["read"] == want_read]
    else:
        result = books

    return jsonify(result)


@app.route("/books/<int:book_id>", methods=["GET"])
def get_book(book_id):
    """Return a single book by ID."""
    book = find_book(book_id)
    if not book:
        abort(404)
    return jsonify(book)


@app.route("/books", methods=["POST"])
def add_book():
    """Add a new book. Expects JSON with title, author, year."""
    global next_id

    data = request.get_json()
    if not data:
        abort(400)

    # basic validation
    required = ["title", "author", "year"]
    missing = [f for f in required if f not in data]
    if missing:
        return jsonify({"error": f"Missing fields: {', '.join(missing)}"}), 400

    new_book = {
        "id": next_id,
        "title": data["title"],
        "author": data["author"],
        "year": data["year"],
        "read": data.get("read", False),  # default to unread
    }
    books.append(new_book)
    next_id += 1

    return jsonify(new_book), 201


@app.route("/books/<int:book_id>", methods=["PUT"])
def update_book(book_id):
    """Update an existing book. Only updates fields that are provided."""
    book = find_book(book_id)
    if not book:
        abort(404)

    data = request.get_json()
    if not data:
        abort(400)

    # only update what was actually sent
    for field in ["title", "author", "year", "read"]:
        if field in data:
            book[field] = data[field]

    return jsonify(book)


@app.route("/books/<int:book_id>", methods=["DELETE"])
def delete_book(book_id):
    """Delete a book by ID."""
    book = find_book(book_id)
    if not book:
        abort(404)

    books.remove(book)
    return jsonify({"message": f"Book {book_id} deleted"}), 200


# --- Error handlers ---

@app.errorhandler(404)
def not_found(e):
    return jsonify({"error": "Book not found"}), 404


@app.errorhandler(400)
def bad_request(e):
    return jsonify({"error": "Bad request"}), 400


if __name__ == "__main__":
    app.run(debug=True)
