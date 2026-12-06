"""
Модуль: tools_pack_writer.py
Назначение: Читает ответ из буфера обмена и сохраняет packs/*.json в компактном построчном виде.
"""
import json
import re
import tkinter as tk
from pathlib import Path


def _format_compact_pack(obj: dict) -> str:
    lines = [
        "{",
        f'  "v": {json.dumps(obj["v"])},',
        f'  "pack": {json.dumps(obj["pack"], ensure_ascii=False)},',
        f'  "topic": {json.dumps(obj["topic"], ensure_ascii=False)},',
        f'  "lang": {json.dumps(obj["lang"], ensure_ascii=False)},',
        f'  "cols": {json.dumps(obj["cols"], ensure_ascii=False)},',
        '  "rows": ['
    ]
    rows = obj.get("rows", [])
    for idx, row in enumerate(rows):
        comma = "," if idx < len(rows) - 1 else ""
        lines.append(f"    {json.dumps(row, ensure_ascii=False)}{comma}")
    lines.extend(["  ]", "}"])
    return "\n".join(lines) + "\n"


def _extract_json_objects(text: str) -> list[dict]:
    decoder = json.JSONDecoder()
    found, pos = [], 0
    while pos < len(text):
        idx = text.find("{", pos)
        if idx == -1:
            break
        try:
            obj, end = decoder.raw_decode(text, idx)
            if isinstance(obj, dict) and obj.get("v") == 2 and obj.get("pack"):
                found.append(obj)
            pos = end
        except json.JSONDecodeError:
            pos = idx + 1
    return found


def save_json_packs_from_clipboard():
    root = tk.Tk()
    root.withdraw()
    try:
        text = root.clipboard_get()
    except Exception:
        print("Буфер обмена пуст!")
        return

    packs = _extract_json_objects(text)
    if not packs:
        print("В буфере обмена не найдено валидных пакетов Spock-Pack v2.")
        return

    base = Path(__file__).resolve().parent / "packs"
    base.mkdir(parents=True, exist_ok=True)
    for obj in packs:
        pack_name = re.sub(r"[^a-zA-Z0-9_-]", "", str(obj["pack"]))
        target = base / f"{pack_name}.json"
        target.write_text(_format_compact_pack(obj), encoding="utf-8")
        print(f"[OK] Сохранено компактно: packs/{pack_name}.json")


if __name__ == "__main__":
    save_json_packs_from_clipboard()
