from backend.models.book import Book
from backend.database import db

def create_book(data):

    book = Book(
        title=data['title'],
        author=data['author'],
        description=data['description', ""],
        user_id=data['user_id']
    )

    db.session.add(book)
    db.session.commit()

    return book

def get_books():
    return Book.query.all()

def get_book(book_id):
    return Book.query.get(book_id)

def update_book(book, data):
    if "title" in data:
        book.title=data['title']
    if "author" in data:
        book.author=data['author']
    if "description" in data:
        book.description=data['description']
    
    db.session.commit()

    return book

def delete_book(book):
    db.session.delete(book)
    db.session.commit()


