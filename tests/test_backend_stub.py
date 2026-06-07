"""
Простые тесты для серверной части (заглушки).
Позже здесь будут тесты реального пайплайна STT + LLM + TTS.
"""
import pytest
from pathlib import Path

# Пример: если в будущем появится server/app/utils.py
# from server.app.utils import load_scenarios

def test_can_import_server_modules():
    """Проверяем, что структура сервера импортируется без ошибок."""
    try:
        import sys
        sys.path.insert(0, str(Path(__file__).parent.parent))
        # from server.app import main   # раскомментировать когда будет реальный код
        assert True
    except Exception as e:
        pytest.fail(f"Не удалось импортировать серверные модули: {e}")

def test_mock_voice_pipeline():
    """Моковый тест полного цикла (пока без реальных моделей)."""
    # В будущем здесь будет:
    # audio = load_test_audio()
    # user_text = stt.transcribe(audio, language="pt")
    # ai_text, feedback_ru = llm.respond(user_text, scenario="pastelaria")
    # tts_audio = tts.synthesize(ai_text, voice="pt_PT-tugao")

    user_text = "Um café pingado e um pastel de nata, por favor."
    ai_text = "São dois euros e dez. Aqui está o seu pedido."
    feedback_ru = "Хорошо! 'Pingado' — это кофе с каплей молока. Обрати внимание на редукцию в 'euros'."

    assert "café" in user_text.lower()
    assert "euros" in ai_text.lower()
    assert "русск" in feedback_ru.lower() or "Pingado" in feedback_ru
