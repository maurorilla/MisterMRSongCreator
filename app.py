import os
from flask import Flask
from config import (
    SQLALCHEMY_DATABASE_URI,
    SQLALCHEMY_TRACK_MODIFICATIONS,
    UPLOAD_FOLDER,
    SONGS_FOLDER,
    OLLAMA_BASE_URL,
    COMFYUI_BASE_URL,
    WORKFLOW_JSON_PATH,
    COMFYUI_OUTPUT_DIR,
)
from extensions import db
from controllers import project_controller


def create_app():
    app = Flask(__name__)
    app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "dev-secret-change-in-production")
    app.config["SQLALCHEMY_DATABASE_URI"] = SQLALCHEMY_DATABASE_URI
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = SQLALCHEMY_TRACK_MODIFICATIONS
    app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
    app.config["SONGS_FOLDER"] = SONGS_FOLDER
    app.config["OLLAMA_BASE_URL"] = OLLAMA_BASE_URL
    app.config["COMFYUI_BASE_URL"] = COMFYUI_BASE_URL
    app.config["WORKFLOW_JSON_PATH"] = WORKFLOW_JSON_PATH
    app.config["COMFYUI_OUTPUT_DIR"] = COMFYUI_OUTPUT_DIR

    os.makedirs(UPLOAD_FOLDER, exist_ok=True)
    os.makedirs(SONGS_FOLDER, exist_ok=True)

    db.init_app(app)
    app.register_blueprint(project_controller)

    with app.app_context():
        db.create_all()

    return app


app = create_app()

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=833)
