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

    # USERS (agora com email)
    user1 = User(name="Rober", email="rober@example.com")
    user2 = User(name="Ana", email="ana@example.com")
    user3 = User(name="Claudia", email="claudia@example.com")

    db.session.add_all([user1, user2, user3])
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

    book3 = Book(
        title="Clarividencia e Poderes ocultos",
        author="Morgan Housel",
        user_id=user3.id
    )

    db.session.add_all([book1, book2, book3])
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

    review3 = Review(
        user_id=user3.id,
        book_id=book3.id,
        rating=0,
        comment="Não gostei"
    )

    db.session.add_all([review1, review2, review3])
    db.session.commit()

    print("Seed completed")