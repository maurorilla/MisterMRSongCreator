import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SQLALCHEMY_DATABASE_URI = f"sqlite:///{os.path.join(BASE_DIR, 'songmanager.db')}"
SQLALCHEMY_TRACK_MODIFICATIONS = False

OLLAMA_BASE_URL = os.environ.get("OLLAMA_BASE_URL", "http://localhost:11434")
COMFYUI_BASE_URL = os.environ.get("COMFYUI_BASE_URL", "http://127.0.0.1:8188")
WORKFLOW_JSON_PATH = os.path.join(BASE_DIR, "WorkflowSong.json")
COMFYUI_OUTPUT_DIR = os.environ.get("COMFYUI_OUTPUT_DIR", r"Z:\ComfyUI\ComfyUI\output\song")
SONGS_FOLDER = os.path.join(BASE_DIR, "songs")
UPLOAD_FOLDER = os.path.join(BASE_DIR, "static", "uploads")
ALLOWED_IMAGE_EXTENSIONS = {"png", "jpg", "jpeg", "gif", "webp"}
MAX_IMAGE_SIZE = 4 * 1024 * 1024  # 4MB

STATUS_CHOICES = [
    ("idea", "Idea"),
    ("draft", "Draft"),
    ("wip", "Work in progress"),
    ("completed", "Completed"),
    ("cancel", "Cancel"),
]
