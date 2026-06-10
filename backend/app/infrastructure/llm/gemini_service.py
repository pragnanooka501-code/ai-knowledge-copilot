from functools import lru_cache

import google.generativeai as genai

from app.core.config import get_settings


class GeminiService:
    def __init__(self, api_key: str, model_name: str) -> None:
        self._api_key = api_key
        self._model_name = model_name
        if api_key:
            genai.configure(api_key=api_key)

    def generate(self, prompt: str) -> str:
        if not self._api_key:
            raise ValueError("GEMINI_API_KEY is not configured")

        model = genai.GenerativeModel(self._model_name)
        response = model.generate_content(prompt)
        return (response.text or "").strip()


@lru_cache
def get_gemini_service() -> GeminiService:
    settings = get_settings()
    return GeminiService(settings.gemini_api_key, settings.gemini_model)
