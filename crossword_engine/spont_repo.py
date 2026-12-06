"""
Модуль: crossword_engine/spont_repo.py
Назначение: Единый репозиторий понятий (формат v2), авто-подсчёт длины слов, страховка языка и фильтр повторов.
"""
import random
from typing import List, Dict, Set
from crossword_engine.pack_loader import load_local_packs

SLANG_STYLES = {
    "business": {"ru": "Деловой", "en": "Business", "it": "Formale"},
    "mocking": {"ru": "Насмешливый", "en": "Mocking", "it": "Ironico"},
    "youth": {"ru": "Молодёжный", "en": "Youth", "it": "Giovanile"},
    "romantic": {"ru": "Романтический", "en": "Romantic", "it": "Romantico"},
}

TOPIC_LABELS = {
    "economy": {"ru": "Экономика", "en": "Economy", "it": "Economia"},
    "sport": {"ru": "Спорт", "en": "Sport", "it": "Sport"},
    "science": {"ru": "Наука", "en": "Science", "it": "Scienza"},
    "culture": {"ru": "Культура", "en": "Culture", "it": "Cultura"},
    "politics": {"ru": "Политика", "en": "Politics", "it": "Politica"},
    "cinema": {"ru": "Кино", "en": "Cinema", "it": "Cinema"},
}

LETTERS_WORD = {"ru": "букв", "en": "letters", "it": "lettere"}

FALLBACK_ITEMS: List[Dict] = [
    {
        "id": "fb_01", "topic": "science",
        "word": {"ru": "РЕЗОНАНС", "en": "RESONANCE", "it": "RISONANZA"},
        "ai_guess": {"ru": "РЕЗОНАНЦ", "en": "RESONANSE", "it": "RISONANSA"},
        "fake_clue": {"ru": "Полное затухание звука в вакууме.", "en": "Complete sound loss in vacuum.", "it": "Assenza di suono nel vuoto."},
        "clues": {
            "business": {"ru": "Резкое возрастание амплитуды колебаний.", "en": "Sharp rise in oscillation amplitude.", "it": "Aumento brusco dell'ampiezza."},
            "mocking": {"ru": "Научное оправдание для орущих соседей.", "en": "Scientific excuse for screaming neighbors.", "it": "Scusa scientifica per i vicini rumorosi."},
            "youth": {"ru": "Дикий вайб, когда всех штырит в унисон.", "en": "Wild vibe when everyone catches the wave.", "it": "Vibe pazzesco tutti all'unisono."},
            "romantic": {"ru": "Когда два сердца бьются на одной частоте.", "en": "Two hearts beating on the same frequency.", "it": "Due cuori sulla stessa frequenza."},
        },
    }
]

def _all_items() -> List[Dict]:
    ext = load_local_packs()
    return ext if ext else FALLBACK_ITEMS

def has_language_pack(lang: str) -> bool:
    return any(lang in it.get("word", {}) for it in _all_items())

def get_available_topics(lang: str = "ru") -> Dict[str, str]:
    found = {it.get("topic", "science") for it in _all_items()}
    return {t: TOPIC_LABELS.get(t, {}).get(lang, t.capitalize()) for t in sorted(found)}

def count_unseen(topics: List[str] | None, seen_ids: Set[str]) -> int:
    pool = [it for it in _all_items() if not topics or it.get("topic") in topics]
    return sum(1 for it in pool if it["id"] not in seen_ids)

def get_round_cards(lang: str = "ru", style: str = "mocking", count: int = 4, topics: List[str] | None = None, seen_ids: Set[str] | None = None) -> List[Dict]:
    style = style if style in SLANG_STYLES else "mocking"
    seen = seen_ids if seen_ids is not None else set()
    all_cards = _all_items()

    pool = [it for it in all_cards if not topics or it.get("topic") in topics] or all_cards
    fresh = [it for it in pool if it["id"] not in seen]
    if len(fresh) < count:
        for it in pool:
            seen.discard(it["id"])
        fresh = list(pool)

    chosen = random.sample(fresh, min(count, len(fresh)))
    topics_map = get_available_topics(lang)
    result = []

    for it in chosen:
        words_map = it.get("word", {})
        eff_lang = lang if lang in words_map else ("ru" if "ru" in words_map else next(iter(words_map)))
        let_lbl = LETTERS_WORD.get(eff_lang, "letters")
        lang_tag = "" if eff_lang == lang else f" [{eff_lang.upper()}]"
        clue_pack = it["clues"].get(style) or next(iter(it["clues"].values()), {})

        result.append({
            "id": it["id"],
            "dir": f"{len(words_map[eff_lang])} {let_lbl} • {topics_map.get(it.get('topic', ''), '')}{lang_tag}",
            "word": words_map[eff_lang],
            "ai_guess": it["ai_guess"].get(eff_lang, words_map[eff_lang]),
            "clue": clue_pack.get(eff_lang, ""),
            "fake_clue": it["fake_clue"].get(eff_lang, ""),
        })
    return result
