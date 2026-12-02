"""Route one chat request to OpenAI, Groq, Gemini, or Ollama."""
from __future__ import annotations

ROUTES = {
    "openai": "https://api.openai.com/v1/chat/completions",
    "groq": "https://api.groq.com/openai/v1/chat/completions",
    "gemini": "https://generativelanguage.googleapis.com/v1beta/models",
    "ollama": "http://localhost:11434/api/chat",
}

class Gateway:
    def route(self, model: str, prompt: str) -> dict:
        text = str(prompt).strip()
        raw = str(model).strip().lower()
        if not text or "/" not in raw:
            raise ValueError("model prefix and prompt required")
        provider, name = raw.split("/", 1)
        if provider not in ROUTES or not name:
            raise ValueError("provider must be openai, groq, gemini, or ollama")
        return {
            "provider": provider,
            "url": ROUTES[provider],
            "body": {"model": name, "messages": [{"role": "user", "content": text}]},
        }

def main() -> None:
    print(Gateway().route("ollama/llama3.2", "Hello")["url"])

if __name__ == "__main__":
    main()
