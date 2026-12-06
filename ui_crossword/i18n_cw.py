"""
Модуль: ui_crossword/i18n_cw.py
Назначение: Полная локализация интерфейса «Спок-ворд» на RU / EN / IT.
"""
from ui_crossword.i18n_ortho import ORTHO_STRINGS

UI_STRINGS = {
    "ru": {
        "title": "СПОК-ВОРД", "win_title": "Спок-Ворд — Семейство Оазис", "score": "Счёт",
        "mode_classic": "Определение", "mode_inverted": "Наизнанку", "mode_ortho": "Орфография",
        "btn_left": "Бред ИИ", "btn_right": "В точку!", "btn_up": "+Буква (-1)", "btn_down": "-Буква (-1)",
        "inv_left": "Левое верно", "inv_right": "Правое верно",
        "author": "Автору", "oasis": "ОАЗИС",
        "round_done": "РАУНД ЗАВЕРШЁН", "round_stat": "Счёт раунда: {score} | Верных: {hits}/{total}",
        "round_mfo": "Начислено в кошелёк: +{mfo} МФО", "timer_log": "Скрытый таймер: {sec} сек.", "new_round": "Новый раунд",
        "msg_start": "Свайпай или жми кнопки!", "msg_hit": "В точку! (+1)", "msg_ai_err": "Ошибка ИИ: {word} (-1)",
        "msg_caught": "Раскусил ИИ! Жми Вправо (+1)", "msg_wrong_rej": "Зря! ИИ был прав (-1)",
        "msg_edit": "Ручная правка клеток (-1). Введите слово и нажмите ОК.", "msg_updated": "Клетки обновлены! Жми «В точку!»",
        "msg_inv_ok": "Верное определение! (+1)", "msg_inv_fail": "Увы, это выдумка ИИ! (-1)",
        "set_title": "⚙️ Настройки (Матрёшка)", "set_mode": "🎮 Режим игры:", "set_topics": "📚 Темы (пусто = все):",
        "set_font": "Размер шрифта", "set_slang": "Сленг определений", "set_theme": "Тема экрана",
        "set_timer": "Показывать таймер на экране", "set_sound": "Звуки (Труба / Котёнок)", "mute_tip": "Вкл/Выкл звуки",
        "set_fine": "🛠️ Тонкая настройка:", "set_lock": "🔒 Штраф (-1) и шаг МФО зафиксированы.",
        "pre_youth": "⚡ Молодёжный", "pre_business": "💼 Деловой", "pre_romantic": "💖 Романтический",
        "pre_mocking": "🃏 Насмешливый", "pre_custom": "🛠️ Пользовательский",
        "thm_color": "🎨 Цветная", "thm_light": "☀️ Светлая", "thm_dark": "🌑 Тёмная", "done": "Готово",
        "lk_title": "👤 Единый Паспорт Спок-Семейства", "lk_bal": "Общий баланс МФО (Спок-Ворд + МузБокс): {bal}",
        "lk_seed": "Ключ восстановления:\n{seed}", "close": "Закрыть",
    },
    "en": {
        "title": "SPOCK-WORD", "win_title": "Spock-Word — Oasis Family", "score": "Score",
        "mode_classic": "Definition", "mode_inverted": "Inverted", "mode_ortho": "Spelling",
        "btn_left": "AI Nonsense", "btn_right": "Spot On!", "btn_up": "+Letter (-1)", "btn_down": "-Letter (-1)",
        "inv_left": "Left is right", "inv_right": "Right is right",
        "author": "To Author", "oasis": "OASIS",
        "round_done": "ROUND COMPLETE", "round_stat": "Round score: {score} | Hits: {hits}/{total}",
        "round_mfo": "Added to wallet: +{mfo} MFI", "timer_log": "Hidden timer: {sec} sec.", "new_round": "New Round",
        "msg_start": "Swipe or tap buttons!", "msg_hit": "Spot on! (+1)", "msg_ai_err": "AI error: {word} (-1)",
        "msg_caught": "Caught AI bug! Tap Right (+1)", "msg_wrong_rej": "Oops! AI was right (-1)",
        "msg_edit": "Manual cell edit (-1). Type word and press OK.", "msg_updated": "Cells updated! Tap «Spot On!»",
        "msg_inv_ok": "Correct definition! (+1)", "msg_inv_fail": "Alas, AI made that up! (-1)",
        "set_title": "⚙️ Settings (Matryoshka)", "set_mode": "🎮 Game mode:", "set_topics": "📚 Topics (empty = all):",
        "set_font": "Font size", "set_slang": "Definitions slang", "set_theme": "Screen theme",
        "set_timer": "Show timer on screen", "set_sound": "Sounds (Trumpet / Kitten)", "mute_tip": "Mute/Unmute sounds",
        "set_fine": "🛠️ Fine tuning:", "set_lock": "🔒 Penalty (-1) and MFI step are locked.",
        "pre_youth": "⚡ Youth", "pre_business": "💼 Business", "pre_romantic": "💖 Romantic",
        "pre_mocking": "🃏 Mocking", "pre_custom": "🛠️ Custom",
        "thm_color": "🎨 Colorful", "thm_light": "☀️ Light", "thm_dark": "🌑 Dark", "done": "Done",
        "lk_title": "👤 Unified Spock-Family Passport", "lk_bal": "Total MFI Balance (Spock-Word + MusicBox): {bal}",
        "lk_seed": "Recovery seed:\n{seed}", "close": "Close",
    },
    "it": {
        "title": "SPOCK-WORD", "win_title": "Spock-Word — Famiglia Oasi", "score": "Punti",
        "mode_classic": "Definizione", "mode_inverted": "Inverso", "mode_ortho": "Ortografia",
        "btn_left": "Errore IA", "btn_right": "Esatto!", "btn_up": "+Lettera (-1)", "btn_down": "-Lettera (-1)",
        "inv_left": "Sinistra esatta", "inv_right": "Destra esatta",
        "author": "All'autore", "oasis": "OASI",
        "round_done": "ROUND COMPLETATO", "round_stat": "Punti round: {score} | Esatti: {hits}/{total}",
        "round_mfo": "Aggiunto al portafoglio: +{mfo} MFI", "timer_log": "Timer nascosto: {sec} sec.", "new_round": "Nuovo Round",
        "msg_start": "Scorri o premi i pulsanti!", "msg_hit": "Esatto! (+1)", "msg_ai_err": "Errore IA: {word} (-1)",
        "msg_caught": "Errore IA scoperto! Premi Destra (+1)", "msg_wrong_rej": "Peccato! L'IA aveva ragione (-1)",
        "msg_edit": "Modifica manuale (-1). Scrivi la parola e premi OK.", "msg_updated": "Celle aggiornate! Premi «Esatto!»",
        "msg_inv_ok": "Definizione corretta! (+1)", "msg_inv_fail": "Purtroppo è un'invenzione dell'IA! (-1)",
        "set_title": "⚙️ Impostazioni (Matrioska)", "set_mode": "🎮 Modalità di gioco:", "set_topics": "📚 Temi (vuoto = tutti):",
        "set_font": "Dimensione testo", "set_slang": "Stile definizioni", "set_theme": "Tema schermo",
        "set_timer": "Mostra timer sullo schermo", "set_sound": "Suoni (Tromba / Gattino)", "mute_tip": "Attiva/Disattiva suoni",
        "set_fine": "🛠️ Regolazione fine:", "set_lock": "🔒 Penalità (-1) e passo MFI bloccati.",
        "pre_youth": "⚡ Giovanile", "pre_business": "💼 Formale", "pre_romantic": "💖 Romantico",
        "pre_mocking": "🃏 Ironico", "pre_custom": "🛠️ Personalizzato",
        "thm_color": "🎨 Colorato", "thm_light": "☀️ Chiaro", "thm_dark": "🌑 Scuro", "done": "Fatto",
        "lk_title": "👤 Passaporto Unico Famiglia Spock", "lk_bal": "Saldo Totale MFI (Spock-Word + MusicBox): {bal}",
        "lk_seed": "Chiave di recupero:\n{seed}", "close": "Chiudi",
    },
}

for _lng, _extra in ORTHO_STRINGS.items():
    UI_STRINGS.setdefault(_lng, {}).update(_extra)

def tr(lang: str, key: str, **kwargs) -> str:
    pack = UI_STRINGS.get(lang, UI_STRINGS["ru"])
    text = pack.get(key, UI_STRINGS["ru"].get(key, key))
    return text.format(**kwargs) if kwargs else text
