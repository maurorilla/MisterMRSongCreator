# MisterMR Song Creator

Web app to manage song projects: lyrics (with Ollama), status, images, and audio generation via ComfyUI.

## Stack

- **Backend:** Python 3, Flask, SQLAlchemy, SQLite  
- **Frontend:** HTML5, Tailwind CSS (dark theme)  
- **Integrations:** Ollama (lyrics), ComfyUI (audio from `WorkflowSong.json`)

## Setup

```bash
cd SongManager
pip install -r requirements.txt
python app.py
```

Open http://localhost:5000

## Config (optional)

- `OLLAMA_BASE_URL` — default `http://localhost:11434`
- `COMFYUI_BASE_URL` — default `http://127.0.0.1:8188`
- `COMFYUI_OUTPUT_DIR` — default `Z:\ComfyUI\ComfyUI\output\song`
- `SONGS_FOLDER` — app’s `songs` folder (generated MP3s copied here as `music_<id>.mp3`)

## Features

- **Projects:** id, song name, description, song style, song text, notes, Ollama model (dropdown), status (Idea / Draft / Work in progress / Completed / Cancel)
- **Ollama:** Loads models from Ollama; “Generate lyrics” fills song text from style + description
- **ComfyUI:** “Generate audio” runs `WorkflowSong.json` with `#SONG-STYLE#`, `#SONG-TEXT#`, `#OUTPUT#` (song/music_), random seed; copies result to `songs/music_<id>.mp3`
- **UI:** Home cards (image + song), edit form with inline save, missing-songs list, square image upload, audio player for generated files
