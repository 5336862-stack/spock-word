"""
Модуль: tools_sync_web_packs.py
Назначение: Копирует JSON-пакеты Spock-Pack v2 из packs/ в docs/spock/packs/ и обновляет docs/spock/manifest.json.
"""
import json
import shutil
from datetime import date
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
SRC_PACKS = BASE_DIR / "packs"
WEB_ROOT = BASE_DIR / "docs" / "spock"
WEB_PACKS = WEB_ROOT / "packs"
MANIFEST_PATH = WEB_ROOT / "manifest.json"
SITE_ORIGIN = "https://coperpetuum.ru"

DEFAULT_ADS = [
    {
        "tag": "ОАЗИС",
        "text": "МузБокс: удвой свои МФО по единому ключу!",
        "url": "https://coperpetuum.ru",
        "is_external": False,
    },
    {
        "tag": "ПДК",
        "text": "Co-Perpetuum: Симулятор дисциплины и соэволюции с ИИ",
        "url": "https://coperpetuum.ru",
        "is_external": False,
    },
]

def sync_web_packs():
    if not SRC_PACKS.exists():
        print("Папка packs/ не найдена!")
        return

    WEB_PACKS.mkdir(parents=True, exist_ok=True)
    entries = []

    for fpath in sorted(SRC_PACKS.glob("*.json")):
        try:
            data = json.loads(fpath.read_text(encoding="utf-8"))
        except Exception as err:
            print(f"[ПРОПУСК] {fpath.name}: {err}")
            continue

        if not isinstance(data, dict) or data.get("v") != 2:
            continue

        shutil.copy2(fpath, WEB_PACKS / fpath.name)
        entries.append({
            "pack": data.get("pack", fpath.stem),
            "topic": str(data.get("topic", "general")).lower(),
            "lang": str(data.get("lang", "ru")).lower(),
            "count": len(data.get("rows", [])),
            "file": fpath.name,
            "url": f"{SITE_ORIGIN}/spock/packs/{fpath.name}",
        })

    manifest = {
        "v": 2,
        "updated": date.today().isoformat(),
        "portal": SITE_ORIGIN,
        "total_packs": len(entries),
        "packs": entries,
        "ads": DEFAULT_ADS,
    }
    MANIFEST_PATH.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"[OK] Скопировано пакетов: {len(entries)} -> docs/spock/packs/")
    print(f"[OK] Обновлён манифест: docs/spock/manifest.json")

if __name__ == "__main__":
    sync_web_packs()
