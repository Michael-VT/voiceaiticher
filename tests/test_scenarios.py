"""
Тесты для загрузки и валидации сценариев.
Проверяем, что все необходимые поля для русскоязычных пользователей присутствуют.
"""
import json
from pathlib import Path
import pytest

SCENARIOS_DIR = Path(__file__).parent.parent / "server" / "data" / "scenarios"

def get_scenario_files():
    return list(SCENARIOS_DIR.glob("*.json"))

@pytest.mark.parametrize("scenario_path", get_scenario_files())
def test_scenario_has_required_fields(scenario_path):
    """Каждый сценарий должен иметь базовые поля + поддержку русского языка."""
    with open(scenario_path, encoding="utf-8") as f:
        data = json.load(f)

    # Обязательные поля
    assert "id" in data
    assert "title_pt" in data
    assert "title_ru" in data
    assert "level" in data
    assert "description_ru" in data
    assert "goals_ru" in data
    assert isinstance(data["goals_ru"], list)

    # Важно для русскоязычных: заметки про типичные ошибки
    assert "common_russian_mistakes" in data
    assert isinstance(data["common_russian_mistakes"], list)
    assert len(data["common_russian_mistakes"]) > 0

    # Ключевые фразы на португальском
    assert "key_phrases_pt" in data
    assert isinstance(data["key_phrases_pt"], list)

def test_at_least_one_scenario_exists():
    """Должен быть хотя бы один сценарий."""
    assert len(get_scenario_files()) >= 1

def test_pastelaria_scenario_content():
    """Проверяем конкретно сценарий pastelaria (если он есть)."""
    pastelaria = SCENARIOS_DIR / "pastelaria.json"
    if not pastelaria.exists():
        pytest.skip("pastelaria.json ещё не создан")

    with open(pastelaria, encoding="utf-8") as f:
        data = json.load(f)

    assert data["id"] == "pastelaria"
    assert "pastel" in " ".join(data.get("key_phrases_pt", [])).lower()
    assert any("pingado" in p.lower() or "café" in p.lower() for p in data.get("key_phrases_pt", []))
    assert any("русск" in m.lower() or "russ" in m.lower() for m in data.get("common_russian_mistakes", []))
