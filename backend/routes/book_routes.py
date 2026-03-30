from flask import Blueprint, request
from backend.utils.responses import success_response, error_response
from backend.services.book_service import (
    create_book,
    get_books,
    get_book,
    update_book,
    delete_book
)

# Cria o Blueprint
book_bp = Blueprint("books", __name__)

# CREATE book
# -------------------------
@book_bp.route("/books", methods=["POST"])
def create():
    data = request.get_json()

    if  data:
        return error_response("Invalid JSON data", 400)
    
    if  "title" not in data or not data["title"].strip():
        return error_response("Title is required", 400)

    if "user_id" not in data:
        return error_response("user_id is required", 400)

    book = create_book(data)

    return success_response(book.to_dict(), 201)


# GET ALL books
# -------------------------
@book_bp.route("/books", methods=["GET"])
def list_books():
    books = get_books()
    
    return success_response([t.to_dict() for t in books])


#get book
@book_bp.route("/books/<int:book_id>", methods=["GET"])
def get_one(book_id):
    book = get_book(book_id)

    if not book:
        return error_response("book not found", 404)
    
    return success_response(book.to_dict())

# UPDATE book
# -------------------------
@book_bp.route("/books/<int:book_id>", methods=["PUT"])
def update(book_id):

    data = request.get_json()

    if not data:
        return error_response("Invalid JSON ", 400)

    book = get_book(book_id)
    
    if not book:
        return error_response("book not found", 404)
    
    if "title" in data and not data["title"].strip():
        return error_response("Title cannot be empty", 400)

    if "title" in data:
        book.title = data["title"]

    if "description" in data:
        book.description = data["description"]
    
    if "author" in data:
        book.author = data["author"]
    
    return success_response(book.to_dict())

# DELETE book
# -------------------------
@book_bp.route("/books/<int:book_id>", methods=["DELETE"])
def delete(book_id):

    book = get_book(book_id)

    if not book:
        return error_response("book not found", 404)
    
    delete_book(book)
    
    return "", 204
