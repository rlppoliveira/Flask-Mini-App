from backend.app import app
from backend.database import db
from backend.models.user import User
from backend.models.book import Book
from backend.models.review import Review

with app.app_context():

    # limpar dados
    db.session.query(Review).delete()
    db.session.query(Book).delete()
    db.session.query(User).delete()

    # USERS
    user1 = User(name="Rober")
    user2 = User(name="Ana")

    db.session.add_all([user1, user2])
    db.session.commit()

    # BOOKS (AGORA COM user_id)
    book1 = Book(
        title="Clean Code",
        author="Robert C. Martin",
        user_id=user1.id
    )

    book2 = Book(
        title="Atomic Habits",
        author="James Clear",
        user_id=user2.id
    )

    db.session.add_all([book1, book2])
    db.session.commit()

    # REVIEWS
    review1 = Review(
        user_id=user1.id,
        book_id=book1.id,
        rating=5,
        comment="Excelente livro!"
    )

    review2 = Review(
        user_id=user2.id,
        book_id=book1.id,
        rating=4,
        comment="Muito bom"
    )

    db.session.add_all([review1, review2])
    db.session.commit()

    print("Seed completed")