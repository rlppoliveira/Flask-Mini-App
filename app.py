from flask import Flask
from database import db

from routes.user_routes import user_bp
from routes.task_routes import task_bp

# IMPORTANTE: importar models
from models.user import User
from models.book import Book
from models.borrow import Borrow

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///database.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

app.register_blueprint(user_bp, url_prefix="/api/v1")
app.register_blueprint(task_bp, url_prefix="/api/v1")


@app.route("/")
def home():
    return {"message": "API is running"}


if __name__ == "__main__":
    with app.app_context():
        db.create_all()

    app.run(debug=True)