import requests
from flask import current_app


class OllamaService:
    def __init__(self):
        self.base_url = None

    def _base_url(self):
        if self.base_url is None:
            self.base_url = current_app.config.get("OLLAMA_BASE_URL", "http://localhost:11434")
        return self.base_url.rstrip("/")

    def list_models(self):
        try:
            r = requests.get(f"{self._base_url()}/api/tags", timeout=10)
            r.raise_for_status()
            data = r.json()
            models = data.get("models") or []
            return [m.get("name", "") for m in models if m.get("name")]
        except Exception as e:
            current_app.logger.warning("Ollama list_models failed: %s", e)
            return []

    def generate_song(self, model: str, style: str, description: str) -> str:
        prompt = f"""Generate song lyrics only (no titles or section labels unless part of the lyrics). 
Style: {style}
Theme/description: {description}
Output only the song lyrics, one line per line of the song. No extra commentary."""

        try:
            r = requests.post(
                f"{self._base_url()}/api/generate",
                json={"model": model, "prompt": prompt, "stream": False},
                timeout=120,
            )
            r.raise_for_status()
            data = r.json()
            return (data.get("response") or "").strip()
        except Exception as e:
            current_app.logger.warning("Ollama generate failed: %s", e)
            return ""


ollama_service = OllamaService()
