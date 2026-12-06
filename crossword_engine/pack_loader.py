"""
Модуль: crossword_engine/pack_loader.py
Назначение: Единый распаковщик формата Spock-Pack v2 и тихая докачка по темам и языкам.
"""
import json
import threading
import urllib.request
from pathlib import Path
from typing import List, Dict

PACKS_DIR = Path(__file__).resolve().parent.parent / "packs"
REMOTE_MANIFEST_URL = "https://coperpetuum.ru"

def _unpack_pack(raw: dict, registry: Dict[str, Dict]):
    if raw.get("v") != 2:
        return
    topic = str(raw.get("topic", "general")).strip().lower()
    lang = str(raw.get("lang", "ru")).strip().lower()
    cols = raw.get("cols", [])
    rows = raw.get("rows", [])
    if not isinstance(cols, list) or not isinstance(rows, list) or "id" not in cols or "word" not in cols:
        return

    for row in rows:
        if not isinstance(row, list) or len(row) != len(cols):
            continue
        rec = dict(zip(cols, row))
        cid = str(rec.get("id", "")).strip()
        word = str(rec.get("word", "")).strip().upper()
        if not cid or not word:
            continue

        card = registry.setdefault(cid, {
            "id": cid, "topic": topic, "word": {}, "ai_guess": {}, "fake_clue": {}, "clues": {}
        })
        card["word"][lang] = word
        card["ai_guess"][lang] = str(rec.get("ai", word)).strip().upper()
        card["fake_clue"][lang] = str(rec.get("fake", "")).strip()

        for col_name, val in rec.items():
            if col_name not in ("id", "word", "ai", "fake"):
                card["clues"].setdefault(col_name, {})[lang] = str(val).strip()

def load_local_packs() -> List[Dict]:
    PACKS_DIR.mkdir(parents=True, exist_ok=True)
    registry: Dict[str, Dict] = {}
    for file_path in sorted(PACKS_DIR.glob("*.json")):
        try:
            raw = json.loads(file_path.read_text(encoding="utf-8"))
            if isinstance(raw, dict):
                _unpack_pack(raw, registry)
        except Exception:
            continue
    return list(registry.values())

def sync_packs_background(topics: List[str] | None = None, lang: str | None = None, on_updated=None):
    """Тихая докачка пакетов v2 с сервера по выбранным темам и запрошенному языку."""
    def _worker():
        PACKS_DIR.mkdir(parents=True, exist_ok=True)
        try:
            with urllib.request.urlopen(REMOTE_MANIFEST_URL, timeout=4) as resp:
                manifest = json.loads(resp.read().decode("utf-8"))
            changed = False
            for entry in manifest.get("packs", []):
                if topics and entry.get("topic") not in topics:
                    continue
                if lang and entry.get("lang") != lang:
                    continue
                fname, url = entry.get("file", ""), entry.get("url", "")
                target = PACKS_DIR / fname
                if fname.endswith(".json") and url and not target.exists():
                    with urllib.request.urlopen(url, timeout=5) as p_resp:
                        target.write_bytes(p_resp.read())
                    changed = True
            if changed and on_updated:
                on_updated()
        except Exception:
            pass

    threading.Thread(target=_worker, daemon=True).start()
