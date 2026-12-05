"""
Модуль: crossword_engine/blind_logic.py
Назначение: Движок «Спок-ворд»: свайпы (классика и «Наизнанку»), правка клеток, скрытый таймер и расчёт МФО.
"""
import time
from typing import List, Dict, Tuple


class BlindCrosswordSession:
    def __init__(self, cards: List[Dict]):
        self.cards = cards
        self.index = 0
        self.score = 0
        self.correct_hits = 0
        self.start_time = time.time()
        self.current_ai_word = ""
        self._load_current()

    def _load_current(self):
        if self.index < len(self.cards):
            self.current_ai_word = self.cards[self.index]["ai_guess"]

    @property
    def is_finished(self) -> bool:
        return self.index >= len(self.cards)

    @property
    def current_card(self) -> Dict:
        return self.cards[self.index] if not self.is_finished else {}

    def swipe(self, direction: str) -> Tuple[bool, str, Dict]:
        """Возвращает (успех, ключ_сообщения, параметры_форматирования)."""
        if self.is_finished:
            return True, "", {}

        item = self.current_card

        if direction in ("INV_LEFT", "INV_RIGHT"):
            right_is_true = (self.index % 2 == 1)
            picked_right = (direction == "INV_RIGHT")
            is_correct = (picked_right == right_is_true)
            self._advance()
            if is_correct:
                self.score += 1
                self.correct_hits += 1
                return True, "msg_inv_ok", {}
            self.score -= 1
            return False, "msg_inv_fail", {}

        is_ai_right = (self.current_ai_word == item["word"])

        if direction == "RIGHT":
            if is_ai_right:
                self.score += 1
                self.correct_hits += 1
                self._advance()
                return True, "msg_hit", {}
            self.score -= 1
            self._advance()
            return False, "msg_ai_err", {"word": item["word"]}

        if direction == "LEFT":
            if not is_ai_right:
                self.score += 1
                self.correct_hits += 1
                self.current_ai_word = item["word"]
                return True, "msg_caught", {}
            self.score -= 1
            return False, "msg_wrong_rej", {}

        if direction in ("UP", "DOWN"):
            self.score -= 1
            return False, "msg_edit", {}

        return False, "", {}

    def apply_cell_edit(self, new_word: str):
        clean = new_word.strip().upper()
        if clean:
            self.current_ai_word = clean

    def _advance(self):
        self.index += 1
        self._load_current()

    def get_summary(self) -> Dict:
        elapsed = round(max(1.0, time.time() - self.start_time), 1)
        earned_mfo = round(max(0.0, self.score * 0.5), 2)
        return {
            "score": self.score,
            "correct_hits": self.correct_hits,
            "total": len(self.cards),
            "elapsed_sec": elapsed,
            "earned_mfo": earned_mfo,
        }
