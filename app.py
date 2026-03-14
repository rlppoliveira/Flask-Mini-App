from flask import Flask, request, jsonify, Blueprint
from routes.user_routes import user_bp
from routes.task_routes import task_bp


app = Flask(__name__)

app.register_blueprint(user_bp, url_prefix="/api/v1")
app.register_blueprint(task_bp, url_prefix="/api/v1")


@app.route("/")
def home():
    return {"message": "API is running"}


if __name__ == "__main__":
    app.run(debug=True)