from backend.database import db

class User(db.Model):

    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)

    books = db.relationship("Book", backref="user", lazy=True)
    
    borrows = db.relationship("Borrow", backref="user", lazy=True)
    reviews = db.relationship("Review", backref="user", lazy=True)

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email
        }