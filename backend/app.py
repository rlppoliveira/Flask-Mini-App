from flask import Flask
from backend.database import db
import os

from backend.routes.user_routes import user_bp
from backend.routes.book_routes import book_bp
from backend.routes.borrow_routes import borrow_bp
from backend.routes.review_route import review_bp

# Importar todos os models para o SQLAlchemy criar as tabelas
from backend.models.user import User
from backend.models.book import Book
from backend.models.borrow import Borrow
from backend.models.review import Review

app = Flask(__name__)

# Caminho absoluto para backend/instance/database.db
BASE_DIR = os.path.abspath(os.path.dirname(__file__))

# garantir que a pasta instance existe
INSTANCE_DIR = os.path.join(BASE_DIR, "instance")
os.makedirs(INSTANCE_DIR, exist_ok=True)

DB_PATH = os.path.join(INSTANCE_DIR, "database.db")

app.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{DB_PATH}"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

# Registar rotas
app.register_blueprint(user_bp, url_prefix="/api/v1")
app.register_blueprint(book_bp, url_prefix="/api/v1")
app.register_blueprint(borrow_bp, url_prefix="/api/v1")
app.register_blueprint(review_bp, url_prefix="/api/v1")

@app.route("/")
def home():
    return {"message": "API is running"}


if __name__ == "__main__":
    with app.app_context():
        db.create_all()
        print(f"Database criada/em uso em: {DB_PATH}")

    app.run(debug=True)