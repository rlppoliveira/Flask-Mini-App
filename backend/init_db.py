from backend.database import db
from backend.app import app

with app.app_context():
    db.drop_all()
    db.create_all()
    print("Database initialized!")
