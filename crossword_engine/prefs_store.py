"""
Модуль: crossword_engine/prefs_store.py
Назначение: Автосохранение и загрузка пользовательских настроек игры в packs/.user_prefs.json.
"""
import json
from pathlib import Path

PREFS_FILE = Path(__file__).resolve().parent.parent / "packs" / ".user_prefs.json"
PERSIST_KEYS = ("lang", "game_mode", "theme_key", "preset_key", "slang_key", "selected_topics", "voice_on", "tts_on", "font_pct")

def load_user_prefs(state: dict):
    try:
        if PREFS_FILE.exists():
            data = json.loads(PREFS_FILE.read_text(encoding="utf-8"))
            if isinstance(data, dict):
                for k in PERSIST_KEYS:
                    if k in data:
                        state[k] = data[k]
    except Exception:
        pass

def save_user_prefs(state: dict):
    try:
        PREFS_FILE.parent.mkdir(parents=True, exist_ok=True)
        payload = {k: state.get(k) for k in PERSIST_KEYS}
        PREFS_FILE.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    except Exception:
        pass
