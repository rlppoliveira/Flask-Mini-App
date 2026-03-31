from backend.database import db
from datetime import datetime

class Borrow(db.Model):
    
    __tablename__="borrows"

    id = db.Column(db.Integer, primary_key=True)
    
    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False
    )

    book_id = db.Column(
        db.Integer,
        db.ForeignKey("books.id"),
        nullable=False
    )

    borrow_at = db.Column(
        db.DateTime,
        default=datetime.now
    )

    return_at = db.Column(
        db.DateTime,
        nullable=True
    )

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.book.title,
            "author": self.book.author,
            "user_id": self.user_id,
            "book_id": self.book_id,
            "borrow_at": self.borrow_at.isoformat(),
            "return_at": self.return_at.isoformat() if self.return_at else None,
                  
        }
    
