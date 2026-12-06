"""
Модуль: crossword_engine/ortho_poll.py
Назначение: Логика режима «Спок-опрос» (Орфография): выбор N правильных слов из 2N и оценка грамотности.
"""
import random
import time
from typing import List, Dict, Set
from crossword_engine.spont_repo import _all_items, LETTERS_WORD


def build_ortho_pool(lang: str = "ru", topics: List[str] | None = None, half_count: int = 5) -> List[Dict]:
    all_cards = _all_items()
    pool = [it for it in all_cards if not topics or it.get("topic") in topics] or all_cards

    valid_pairs = []
    for it in pool:
        w_map = it.get("word", {})
        ai_map = it.get("ai_guess", {})
        eff_lang = lang if lang in w_map else ("ru" if "ru" in w_map else next(iter(w_map)))
        w_true = w_map.get(eff_lang, "").strip().upper()
        w_err = ai_map.get(eff_lang, "").strip().upper()
        if w_true and w_err and w_true != w_err:
            valid_pairs.append((it["id"], eff_lang, w_true, w_err))

    if len(valid_pairs) < half_count * 2:
        sample = random.choices(valid_pairs, k=half_count * 2) if valid_pairs else []
    else:
        sample = random.sample(valid_pairs, half_count * 2)

    options = []
    for idx, (cid, eff_lang, w_true, w_err) in enumerate(sample):
        is_right = idx < half_count
        shown_word = w_true if is_right else w_err
        let_lbl = LETTERS_WORD.get(eff_lang, "letters")
        options.append({
            "idx": idx,
            "id": cid,
            "text": shown_word,
            "correct_word": w_true,
            "is_correct": is_right,
            "hint": f"{len(shown_word)} {let_lbl}",
        })

    random.shuffle(options)
    for new_i, opt in enumerate(options):
        opt["idx"] = new_i
    return options


class OrthoPollSession:
    def __init__(self, options: List[Dict], style: str = "mocking"):
        self.options = options
        self.style = style
        self.target_count = max(1, len(options) // 2)
        self.selected: Set[int] = set()
        self.is_finished = False
        self.start_time = time.time()

    def toggle_index(self, idx: int):
        if self.is_finished:
            return
        if idx in self.selected:
            self.selected.remove(idx)
        elif len(self.selected) < self.target_count:
            self.selected.add(idx)

    @property
    def can_submit(self) -> bool:
        return not self.is_finished and len(self.selected) == self.target_count

    def submit(self):
        if self.can_submit:
            self.is_finished = True

    def get_summary(self) -> Dict:
        elapsed = round(max(1.0, time.time() - self.start_time), 1)
        hits = sum(1 for opt in self.options if opt["idx"] in self.selected and opt["is_correct"])
        total = self.target_count
        pct = int(round((hits / total) * 100)) if total else 0
        net_score = hits - (total - hits)
        earned_mfo = round(max(0.0, net_score * 0.5), 2)

        tier = "high" if pct >= 80 else ("mid" if pct >= 60 else "low")
        verdict_key = f"ortho_v_{self.style}_{tier}"
        return {
            "score": net_score,
            "correct_hits": hits,
            "total": total,
            "accuracy_pct": pct,
            "elapsed_sec": elapsed,
            "earned_mfo": earned_mfo,
            "verdict_key": verdict_key,
        }
