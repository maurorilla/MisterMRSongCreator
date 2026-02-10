# 🎵 MisterMR Song Creator

A **dark-themed web app** to create and manage song projects: write or generate lyrics with **Ollama**, then generate audio with **ComfyUI** (Ace Step 1.5). Store everything in one place with cover images, status, and notes.

---

## ✨ What it does

- 📝 **Create projects** — Song name, description, style, lyrics, notes, and an Ollama model (dropdown).
- 🤖 **Generate lyrics** — Uses Ollama to write song text from your style + description.
- 🎹 **Generate audio** — Sends your lyrics and style to ComfyUI; the workflow creates an MP3 and the app copies it to your project.
- 🖼️ **Cover image** — Upload a square image per song for the home grid.
- 📊 **Status** — Track each song: Idea → Draft → Work in progress → Completed (or Cancel).
- 🎧 **Play & manage** — See which songs have no audio yet (Missing songs), play generated files in the browser.

---

## 🛠 Stack

| Layer      | Tech |
|-----------|------|
| **Backend**  | Python 3, Flask, SQLAlchemy, SQLite |
| **Frontend** | HTML5, semantic CSS (dark theme, no CDN) |
| **Lyrics**   | [Ollama](https://ollama.ai) (local LLM) |
| **Audio**    | [ComfyUI](https://github.com/comfyanonymous/ComfyUI) + Ace Step 1.5 workflow |

---

## 📋 Prerequisites

- **Python 3** (e.g. 3.10+)
- **Ollama** (optional, for “Generate lyrics”) — running on `http://localhost:11434`
- **ComfyUI** (optional, for “Generate audio”) — running on `http://127.0.0.1:8188` with Ace Step 1.5 nodes and `WorkflowSong.json`-compatible workflow

---

## 🚀 Quick start

### Windows (recommended)

1. **Setup** (once)  
   Double-click **`setup.bat`** — creates a Python venv and installs dependencies.

2. **Run**  
   Double-click **`run.bat`** — starts the app.

3. Open in browser: **http://localhost:833**

### Manual (any OS)

```bash
cd SongManager
python -m venv venv
# Windows: venv\Scripts\activate
# Linux/macOS: source venv/bin/activate
pip install -r requirements.txt
python app.py
```

Then open **http://localhost:833**

---

## 📁 Project structure

```
SongManager/
├── app.py              # Flask app entry
├── config.py           # DB, URLs, paths, status list
├── extensions.py       # SQLAlchemy db
├── requirements.txt
├── setup.bat / run.bat # Windows venv setup & run
├── WorkflowSong.json   # ComfyUI workflow (Ace Step 1.5)
├── controllers/        # Routes & request handling
├── models/            # SQLAlchemy Project model
├── services/           # Ollama & ComfyUI API calls
├── static/
│   └── css/app.css    # Dark theme, no inline styles
├── templates/         # HTML (base, index, form, missing)
├── songs/             # Generated MP3s (music_<id>.mp3) — gitignored
└── static/uploads/    # Project cover images — gitignored
```

---

## ⚙️ Configuration

Set these **environment variables** (optional) before running:

| Variable | Default | Description |
|----------|---------|-------------|
| `OLLAMA_BASE_URL` | `http://localhost:11434` | Ollama API base URL |
| `COMFYUI_BASE_URL` | `http://127.0.0.1:8188` | ComfyUI API base URL |
| `COMFYUI_OUTPUT_DIR` | `Z:\ComfyUI\ComfyUI\output\song` | Where ComfyUI writes the MP3 (e.g. `song/music_00001.mp3`) |
| `SECRET_KEY` | (dev default) | Flask secret; set in production |

The app copies the generated file from ComfyUI’s output folder into **`songs/`** as **`music_<project_id>.mp3`**.

---

## 🎯 Features in detail

| Feature | Description |
|--------|-------------|
| 🏠 **Home** | Card grid: cover image (or ♪), song name, status. Click to edit. |
| ➕ **New project** | Create with name, description, style, model, status. Save then use Generate lyrics/audio. |
| ✏️ **Edit** | Change name, description, style, lyrics, notes, model, status. Save anytime. |
| 🤖 **Generate lyrics** | Calls Ollama with style + description; result is written into Song text (you can edit after). |
| 🎹 **Generate audio** | Injects style, lyrics, and a random seed into `WorkflowSong.json`, runs ComfyUI, then copies the first MP3 to `songs/music_<id>.mp3`. |
| 🖼️ **Cover image** | Upload a square image per project (PNG, JPG, etc.; max 4 MB). Shown on home and missing list. |
| 📋 **Missing songs** | List of projects that don’t have an MP3 yet; link to edit and generate. |
| 🎧 **Playback** | If `songs/music_<id>.mp3` exists, an audio player is shown on the project page. |

---

## 🔗 Repo

**[github.com/maurorilla/MisterMRSongCreator](https://github.com/maurorilla/MisterMRSongCreator)**

---

*Built with Flask, Ollama, and ComfyUI — no CDN, local-first.*
