from database import db

class User(db.Model):

    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)

    tasks = db.relationship(
        "Task",
        backref="user",
        cascade= "all, delete",
        lazy=True
    )

    borrows = db.relationship("Borrow", backref="user", lazy=True)
    reviews = db.relationship("Review", backref="user", lazy=True)

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name
        }