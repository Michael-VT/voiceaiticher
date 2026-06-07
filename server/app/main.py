"""
voiceaiticher — серверная часть (FastAPI)

Пока это заглушка для Phase 1-2.
В будущем здесь будет:
- /start_session
- /process_audio (принимает аудио, возвращает STT + LLM ответ + TTS)
- /journal
- интеграция с Ollama, Piper, Whisper (CAMÕES модели)
"""

from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
import uvicorn

app = FastAPI(title="voiceaiticher API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # В проде ограничить
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class StartSessionRequest(BaseModel):
    scenario_id: str
    user_level: Optional[str] = "A1-A2"  # или определять автоматически

class ProcessResponse(BaseModel):
    user_text: str
    ai_text: str
    feedback_ru: str
    audio_url: Optional[str] = None  # позже — ссылка на сгенерированное аудио

@app.get("/")
def root():
    return {"message": "voiceaiticher backend is running. Portuguese practice for Russian speakers."}

@app.post("/start_session")
def start_session(req: StartSessionRequest):
    """Начинает новую практику по сценарию."""
    return {
        "session_id": "sess_" + req.scenario_id + "_001",
        "scenario_id": req.scenario_id,
        "greeting_pt": "Olá! Vamos praticar esta situação?",
        "greeting_ru": "Привет! Давай попрактикуем эту ситуацию на европейском португальском.",
        "level": req.user_level
    }

@app.post("/process_audio", response_model=ProcessResponse)
async def process_audio(
    session_id: str,
    file: UploadFile = File(...),
    scenario_id: Optional[str] = None
):
    """
    Принимает аудио от пользователя.
    Сейчас — заглушка.
    В будущем:
      1. Сохранить файл
      2. STT через whisper (CAMÕES EP модель)
      3. LLM (Ollama) — ответ в роли + обратная связь
      4. TTS через Piper (pt_PT-tugão)
      5. Вернуть текст + обратную связь на русском + ссылку на аудио
    """
    # Временная заглушка
    return ProcessResponse(
        user_text="[транскрипт будет здесь после подключения STT]",
        ai_text="Muito bem! Vamos continuar?",
        feedback_ru="Пока заглушка. В следующей версии здесь будет реальная обратная связь с учётом типичных ошибок русскоязычных (редукция, R, предлоги и т.д.).",
        audio_url=None
    )

@app.get("/scenarios")
def get_scenarios():
    """Список доступных сценариев (позже будет из файлов)."""
    return [
        {"id": "pastelaria", "title_pt": "Na pastelaria", "title_ru": "В пастеларии", "level": "A1"},
        {"id": "metro", "title_pt": "No metro / estação", "title_ru": "В метро / на станции", "level": "A1-A2"},
        {"id": "vizinho", "title_pt": "Com o vizinho", "title_ru": "С соседом", "level": "A2"},
    ]

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
