from flask import Blueprint, request

from backend.database import db
from backend.models.review import Review
from backend.models.user import User
from backend.models.book import Book
from backend.utils.responses import success_response, error_response

review_bp = Blueprint("review_bp", __name__)


@review_bp.route("/reviews", methods=["GET"])
def get_reviews():
    reviews = Review.query.all()
    return success_response([review.to_dict() for review in reviews])


@review_bp.route("/reviews", methods=["POST"])
def create_review():
    data = request.get_json()

    rating = data.get("rating")
    comment = data.get("comment")
    user_id = data.get("user_id")
    book_id = data.get("book_id")

    if not rating or not user_id or not book_id:
        return error_response("rating, user_id and book_id are required", 400)

    if rating < 1 or rating > 5:
        return error_response("rating must be between 1 and 5", 400)

    user = User.query.get(user_id)
    if not user:
        return error_response("User not found", 404)

    book = Book.query.get(book_id)
    if not book:
        return error_response("Book not found", 404)

    review = Review(
        rating=rating,
        comment=comment,
        user_id=user_id,
        book_id=book_id,
    )

    db.session.add(review)
    db.session.commit()

    return success_response(review.to_dict(), 201)


@review_bp.route("/books/<int:book_id>/reviews", methods=["GET"])
def get_book_reviews(book_id):
    book = Book.query.get(book_id)

    if not book:
        return error_response("Book not found", 404)

    reviews = Review.query.filter_by(book_id=book_id).all()

    return success_response([review.to_dict() for review in reviews])