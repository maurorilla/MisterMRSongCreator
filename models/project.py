from datetime import datetime
from extensions import db


class Project(db.Model):
    __tablename__ = "projects"

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    song_name = db.Column(db.String(255), nullable=False, default="")
    description = db.Column(db.Text, default="")
    song_style = db.Column(db.String(255), default="")
    song_text = db.Column(db.Text, default="")
    notes = db.Column(db.Text, default="")
    ollama_model = db.Column(db.String(128), default="")
    status = db.Column(db.String(32), default="idea")
    image_path = db.Column(db.String(512), nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def to_dict(self):
        return {
            "id": self.id,
            "song_name": self.song_name,
            "description": self.description,
            "song_style": self.song_style,
            "song_text": self.song_text,
            "notes": self.notes,
            "ollama_model": self.ollama_model,
            "status": self.status,
            "image_path": self.image_path,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
        }

    def audio_filename(self):
        return f"music_{self.id}.mp3"
