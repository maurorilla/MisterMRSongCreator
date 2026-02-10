import os
from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify, current_app, send_from_directory
from extensions import db
from models import Project
from services import ollama_service, comfyui_service
from config import UPLOAD_FOLDER, SONGS_FOLDER, ALLOWED_IMAGE_EXTENSIONS, MAX_IMAGE_SIZE, STATUS_CHOICES

project_controller = Blueprint("project", __name__)


def allowed_image(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_IMAGE_EXTENSIONS


@project_controller.route("/")
def index():
    projects = Project.query.order_by(Project.updated_at.desc()).all()
    return render_template("index.html", projects=projects, status_choices=STATUS_CHOICES)


@project_controller.route("/songs/<path:filename>")
def serve_song(filename):
    folder = current_app.config["SONGS_FOLDER"]
    return send_from_directory(folder, filename, mimetype="audio/mpeg")


@project_controller.route("/missing")
def missing():
    projects = Project.query.order_by(Project.id).all()
    missing_songs = [p for p in projects if not _has_audio(p)]
    return render_template("missing.html", projects=missing_songs, status_choices=STATUS_CHOICES)


@project_controller.route("/project/new", methods=["GET", "POST"])
def new():
    if request.method == "GET":
        models = ollama_service.list_models()
        return render_template("project_form.html", project=None, ollama_models=models, status_choices=STATUS_CHOICES)
    return _save_project(None)


@project_controller.route("/project/<int:id>", methods=["GET", "POST"])
def view(id):
    project = Project.query.get_or_404(id)
    if request.method == "GET":
        models = ollama_service.list_models()
        return render_template(
            "project_form.html",
            project=project,
            ollama_models=models,
            status_choices=STATUS_CHOICES,
            has_audio=_has_audio(project),
        )
    return _save_project(project)


@project_controller.route("/project/<int:id>/update", methods=["POST"])
def update(id):
    project = Project.query.get_or_404(id)
    project.song_name = request.form.get("song_name", "").strip() or project.song_name
    project.description = request.form.get("description", "").strip()
    project.song_style = request.form.get("song_style", "").strip()
    project.song_text = request.form.get("song_text", "").strip()
    project.notes = request.form.get("notes", "").strip()
    project.ollama_model = request.form.get("ollama_model", "").strip()
    project.status = request.form.get("status", "idea").strip() or "idea"
    db.session.commit()
    if request.headers.get("X-Requested-With") == "XMLHttpRequest":
        return jsonify({"ok": True})
    flash("Saved.")
    return redirect(url_for("project.view", id=project.id))


@project_controller.route("/api/ollama/models")
def api_ollama_models():
    models = ollama_service.list_models()
    return jsonify(models)


@project_controller.route("/project/<int:id>/generate", methods=["POST"])
def generate(id):
    project = Project.query.get_or_404(id)
    model = request.form.get("ollama_model") or project.ollama_model
    if not model:
        flash("Select an Ollama model first.", "error")
        return redirect(url_for("project.view", id=id))
    text = ollama_service.generate_song(model, project.song_style or "", project.description or "")
    if text:
        project.song_text = text
        db.session.commit()
        flash("Lyrics generated.")
    else:
        flash("Generation failed. Is Ollama running and the model available?", "error")
    return redirect(url_for("project.view", id=id))


@project_controller.route("/project/<int:id>/generate-audio", methods=["POST"])
def generate_audio(id):
    project = Project.query.get_or_404(id)
    ok, msg = comfyui_service.run_workflow(
        project.song_style or "",
        project.song_text or "",
        project.id,
    )
    if ok:
        flash("Audio generated and saved.")
    else:
        flash(f"Audio generation failed: {msg}", "error")
    return redirect(url_for("project.view", id=id))


@project_controller.route("/project/<int:id>/upload-image", methods=["POST"])
def upload_image(id):
    project = Project.query.get_or_404(id)
    if "image" not in request.files:
        flash("No file selected.", "error")
        return redirect(url_for("project.view", id=id))
    f = request.files["image"]
    if f.filename == "":
        flash("No file selected.", "error")
        return redirect(url_for("project.view", id=id))
    if not allowed_image(f.filename):
        flash("Invalid image type.", "error")
        return redirect(url_for("project.view", id=id))
    f.seek(0, 2)
    size = f.tell()
    f.seek(0)
    if size > MAX_IMAGE_SIZE:
        flash("Image too large.", "error")
        return redirect(url_for("project.view", id=id))
    os.makedirs(UPLOAD_FOLDER, exist_ok=True)
    ext = f.filename.rsplit(".", 1)[1].lower()
    filename = f"project_{id}.{ext}"
    filepath = os.path.join(UPLOAD_FOLDER, filename)
    f.save(filepath)
    project.image_path = f"uploads/{filename}"
    db.session.commit()
    flash("Image uploaded.")
    return redirect(url_for("project.view", id=id))


def _save_project(project):
    song_name = request.form.get("song_name", "").strip()
    if not song_name:
        flash("Song name is required.", "error")
        models = ollama_service.list_models()
        return render_template(
            "project_form.html",
            project=project,
            ollama_models=models,
            status_choices=STATUS_CHOICES,
        ), 400
    if project is None:
        project = Project(song_name=song_name)
        db.session.add(project)
    else:
        project.song_name = song_name
    project.description = request.form.get("description", "").strip()
    project.song_style = request.form.get("song_style", "").strip()
    project.song_text = request.form.get("song_text", "").strip()
    project.notes = request.form.get("notes", "").strip()
    project.ollama_model = request.form.get("ollama_model", "").strip()
    project.status = request.form.get("status", "idea").strip() or "idea"
    db.session.commit()
    flash("Project saved.")
    return redirect(url_for("project.view", id=project.id))


def _has_audio(project):
    path = os.path.join(current_app.config["SONGS_FOLDER"], project.audio_filename())
    return os.path.isfile(path)
