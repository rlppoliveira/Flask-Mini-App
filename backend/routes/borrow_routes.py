from datetime import datetime
from flask import Blueprint, request

from backend.database import db
from backend.models.borrow import Borrow
from backend.models.user import User
from backend.models.book import Book
from backend.utils.responses import success_response, error_response

borrow_bp = Blueprint("borrow_bp", __name__)

@borrow_bp.route("/borrow", methods=["POST"])
def borrow_book():
    data = request.get_json()

    user_id = data.get("user_id")
    book_id = data.get("book_id")

    if not user_id or not book_id:
        return error_response("user_id and book_id are required", 400)

    user = User.query.get(user_id)
    if not user:
        return error_response("User not found", 404)

    book = Book.query.get(book_id)
    if not book:
        return error_response("Book not found", 404)

    active_borrow = Borrow.query.filter_by(
        book_id=book_id,
        return_at=None
    ).first()

    if active_borrow:
        return error_response("Book is already borrowed", 400)

    borrow = Borrow(
        user_id=user_id,
        book_id=book_id
    )

    db.session.add(borrow)
    db.session.commit()

    return success_response(borrow.to_dict(), 201)


@borrow_bp.route("/return", methods=["POST"])
def return_book():
    data = request.get_json()

    book_id = data.get("book_id")

    if not book_id:
        return error_response("book_id is required", 400)

    borrow = Borrow.query.filter_by(
        book_id=book_id,
        return_at=None
    ).first()

    if not borrow:
        return error_response("This book is not currently borrowed", 404)

    borrow.return_at = datetime.now()

    db.session.commit()

    return success_response(
        {
            "message": "Book returned successfully",
            "borrow": borrow.to_dict()
        }
    )

@borrow_bp.route("/users/<int:user_id>/borrowed-books", methods=["GET"])
def get_user_borrowed_books(user_id):
    user = User.query.get(user_id)

    if not user:
        return error_response("User not found", 404)

    borrows = Borrow.query.filter_by(
        user_id=user_id,
        return_at=None
    ).all()

    books = []

    for borrow in borrows:
        books.append({
            "borrow_id": borrow.id,
            "borrow_date": borrow.borrow_date.isoformat(),
            "book": borrow.book.to_dict()
        })

    return success_response(books)

@borrow_bp.route("/borrows/book/<int:book_id>/return", methods=["PUT"])
def return_book_restful(book_id):

    borrow = Borrow.query.filter_by(
        book_id=book_id,
        return_at=None
    ).first()

    if not borrow:
        return error_response("This book is not currently borrowed", 404)

    borrow.return_at = datetime.utcnow()
    db.session.commit()

    return success_response({
        "message": "Book returned successfully",
        "borrow": borrow.to_dict()
    })