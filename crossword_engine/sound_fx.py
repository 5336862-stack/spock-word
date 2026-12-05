"""
Модуль: crossword_engine/sound_fx.py
Назначение: Генератор мелодичных звуковых реакций («Победная труба» и «Писк котёнка») в отдельном потоке.
"""
import sys
import time
import threading

try:
    import winsound
except ImportError:
    winsound = None


def _play_sequence(notes: list[tuple[int, int]]):
    if winsound is None:
        return
    for freq, dur in notes:
        if freq <= 0:
            time.sleep(dur / 1000.0)
        else:
            winsound.Beep(freq, dur)


def play_fx(kind: str, enabled: bool = True):
    """Воспроизводит 'trumpet' (победа) или 'kitten' (ошибка/правка) без блокировки UI."""
    if not enabled or winsound is None:
        return

    if kind == "trumpet":
        # Победная фанфара трубы (До - Ми - Соль - До2)
        seq = [(523, 90), (659, 90), (784, 110), (1046, 220)]
    elif kind == "kitten":
        # Мягкий мяукающий писк котёнка («ой, не ругайтесь!»)
        seq = [(980, 75), (1240, 85), (860, 130)]
    else:
        return

    threading.Thread(target=_play_sequence, args=(seq,), daemon=True).start()
