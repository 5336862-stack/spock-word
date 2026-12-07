"""
Модуль: crossword_engine/sound_fx.py
Назначение: Звуковые реакции («Труба» / «Котёнок») и кроссплатформенная озвучка текста (TTS) на Windows и Android.
"""
import re
import subprocess
import sys
import threading
import time

try:
    import winsound
except ImportError:
    winsound = None

_TTS_LOCK = threading.Lock()
_ANDROID_TTS = None

def _play_sequence(notes: list[tuple[int, int]]):
    if winsound is None:
        return
    for freq, dur in notes:
        time.sleep(dur / 1000.0) if freq <= 0 else winsound.Beep(freq, dur)

def play_fx(kind: str, enabled: bool = True):
    if not enabled or winsound is None:
        return
    seq = [(523, 90), (659, 90), (784, 110), (1046, 220)] if kind == "trumpet" else [(980, 75), (1240, 85), (860, 130)]
    threading.Thread(target=_play_sequence, args=(seq,), daemon=True).start()

def _speak_worker(clean_txt: str, lang: str):
    global _ANDROID_TTS
    with _TTS_LOCK:
        if sys.platform == "win32":
            safe = clean_txt.replace("'", " ").replace('"', " ")
            ps = f"Add-Type -AssemblyName System.Speech; $s=New-Object System.Speech.Synthesis.SpeechSynthesizer; $s.Rate=1; $s.Speak('{safe}')"
            try:
                subprocess.run(["powershell", "-NoProfile", "-Command", ps], creationflags=0x08000000, timeout=12)
            except Exception:
                pass
            return
        try:
            from jnius import autoclass
            Locale = autoclass("java.util.Locale")
            TTS = autoclass("android.speech.tts.TextToSpeech")
            PythonActivity = autoclass("org.kivy.android.PythonActivity")
            if _ANDROID_TTS is None:
                _ANDROID_TTS = TTS(PythonActivity.mActivity, None)
                time.sleep(0.35)
            loc = Locale("it", "IT") if lang == "it" else (Locale.US if lang == "en" else Locale("ru", "RU"))
            _ANDROID_TTS.setLanguage(loc)
            _ANDROID_TTS.speak(clean_txt, TTS.QUEUE_FLUSH, None, "spock_utt")
        except Exception:
            pass

def speak_text(text: str, lang: str = "ru", enabled: bool = False):
    """Озвучивает текст вслух в фоновом потоке без блокировки интерфейса."""
    if not enabled or not text:
        return
    clean = re.sub(r"[^\w\s.,!?—–-]", " ", text, flags=re.UNICODE).strip()
    if clean:
        threading.Thread(target=_speak_worker, args=(clean, lang), daemon=True).start()
