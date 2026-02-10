import json
import os
import random
import time
import shutil
import requests
from flask import current_app


class ComfyUIService:
    def __init__(self):
        self.workflow_path = None
        self.base_url = None
        self.output_dir = None
        self.songs_folder = None

    def _config(self):
        if self.workflow_path is None:
            self.workflow_path = current_app.config["WORKFLOW_JSON_PATH"]
            self.base_url = current_app.config.get("COMFYUI_BASE_URL", "http://127.0.0.1:8188").rstrip("/")
            self.output_dir = current_app.config.get("COMFYUI_OUTPUT_DIR", "").replace("/", os.sep)
            self.songs_folder = current_app.config.get("SONGS_FOLDER", "").replace("/", os.sep)
        return self.workflow_path, self.base_url, self.output_dir, self.songs_folder

    def run_workflow(self, song_style: str, song_text: str, project_id: int) -> tuple[bool, str]:
        workflow_path, base_url, output_dir, songs_folder = self._config()
        if not os.path.isdir(songs_folder):
            os.makedirs(songs_folder, exist_ok=True)

        with open(workflow_path, "r", encoding="utf-8") as f:
            workflow = json.load(f)

        seed = random.randint(1, 2**31 - 1)
        # Node 94: TextEncodeAceStepAudio1.5 (tags, lyrics, seed)
        if "94" in workflow and "inputs" in workflow["94"]:
            workflow["94"]["inputs"]["tags"] = song_style or ""
            workflow["94"]["inputs"]["lyrics"] = song_text or ""
            workflow["94"]["inputs"]["seed"] = seed
        # Node 107: SaveAudioMP3 (filename_prefix). ComfyUI writes to output_dir; prefix is relative to it
        if "107" in workflow and "inputs" in workflow["107"]:
            workflow["107"]["inputs"]["filename_prefix"] = "song/music_"
        # Node 3: KSampler seed (optional, some workflows use it)
        if "3" in workflow and "inputs" in workflow["3"]:
            workflow["3"]["inputs"]["seed"] = seed

        try:
            r = requests.post(
                f"{base_url}/prompt",
                json={"prompt": workflow},
                timeout=30,
            )
            r.raise_for_status()
            data = r.json()
            prompt_id = data.get("prompt_id")
            if not prompt_id:
                return False, "No prompt_id in response"
        except requests.RequestException as e:
            current_app.logger.warning("ComfyUI submit failed: %s", e)
            return False, str(e)

        # Poll history until completion and find output file
        for _ in range(120):
            time.sleep(2)
            try:
                hist = requests.get(f"{base_url}/history/{prompt_id}", timeout=10)
                hist.raise_for_status()
                history = hist.json()
                if prompt_id not in history:
                    continue
                entry = history[prompt_id]
                if "outputs" not in entry:
                    continue
                outputs = entry["outputs"]
                # SaveAudioMP3 node "107" -> "audio" list with filename
                if "107" in outputs and "audio" in outputs["107"]:
                    audio_list = outputs["107"]["audio"]
                    if audio_list:
                        # Typically [{"filename": "music_00001.mp3", "subfolder": "song", "type": "output"}]
                        info = audio_list[0] if isinstance(audio_list[0], dict) else {"filename": audio_list[0]}
                        filename = info.get("filename") or (audio_list[0] if isinstance(audio_list[0], str) else None)
                        subfolder = info.get("subfolder", "song")
                        if filename:
                            src = os.path.join(output_dir, subfolder, filename)
                            if os.path.isfile(src):
                                dest = os.path.join(songs_folder, f"music_{project_id}.mp3")
                                shutil.copy2(src, dest)
                                return True, dest
                            # Try without subfolder
                            src_alt = os.path.join(output_dir, filename)
                            if os.path.isfile(src_alt):
                                dest = os.path.join(songs_folder, f"music_{project_id}.mp3")
                                shutil.copy2(src_alt, dest)
                                return True, dest
                # Status might indicate failure
                if "status" in entry and entry.get("status", {}).get("status_str") == "error":
                    return False, entry.get("status", {}).get("messages", ["Execution error"])[0]
            except requests.RequestException:
                pass

        return False, "Timeout waiting for ComfyUI output"


comfyui_service = ComfyUIService()
