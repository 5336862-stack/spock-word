"""
Модуль: ui_crossword/state.py
Назначение: Состояние интерфейса Кроссворда, темы оформления, фильтр тем и антиповтор.
"""
import flet as ft

THEMES_GALLERY = {
    "color": {
        "label": "🎨 Цветная",
        "mode": ft.ThemeMode.DARK,
        "page_bg": ft.Colors.INDIGO_900,
        "frame_bg": ft.Colors.DEEP_PURPLE_900,
        "accent": ft.Colors.AMBER_400,
        "card_bg": ft.Colors.INDIGO_800,
    },
    "light": {
        "label": "☀️ Светлая",
        "mode": ft.ThemeMode.LIGHT,
        "page_bg": ft.Colors.BLUE_GREY_100,
        "frame_bg": ft.Colors.WHITE,
        "accent": ft.Colors.BLUE_700,
        "card_bg": ft.Colors.BLUE_GREY_50,
    },
    "dark": {
        "label": "🌑 Тёмная",
        "mode": ft.ThemeMode.DARK,
        "page_bg": ft.Colors.BLUE_GREY_900,
        "frame_bg": ft.Colors.BLUE_GREY_800,
        "accent": ft.Colors.CYAN_300,
        "card_bg": ft.Colors.BLUE_GREY_700,
    },
}

PRESETS_CONFIG = {
    "youth": {"label": "⚡ Молодёжный", "slang": "youth", "show_timer": False, "voice": True, "font_scale": 1.0},
    "business": {"label": "💼 Деловой", "slang": "business", "show_timer": True, "voice": False, "font_scale": 1.0},
    "senior": {"label": "👓 Пенсионерский", "slang": "business", "show_timer": False, "voice": True, "font_scale": 1.25},
    "mocking": {"label": "🃏 Насмешливый", "slang": "mocking", "show_timer": False, "voice": True, "font_scale": 1.0},
    "custom": {"label": "🛠️ Пользовательский", "slang": "mocking", "show_timer": True, "voice": True, "font_scale": 1.0},
}

CW_STATE = {
    "lang": "ru",
    "theme_key": "color",
    "preset_key": "mocking",
    "slang_key": "mocking",
    "selected_topics": [],
    "seen_ids": set(),
    "show_timer": False,
    "voice_on": True,
    "font_scale": 1.0,
    "is_mobile": False,
    "balance_mfo": 0.0,
    "user_id": "u_local",
    "recovery_seed": "аккорд-ветер-волна-голос-струна-ритм",
    "feedback_msg": "Свайпай или жми кнопки!",
    "feedback_ok": True,
    "edit_mode": False,
    "feedback_key": "msg_start",
    "feedback_kw": {},
}

AUTHOR_CONTACTS = {
    "email": "author@musicbox-lab.ru",
    "max": "https://max.ru",
    "tg": "https://t.me",
    "wa": "https://wa.me",
    "ok": "https://ok.ru",
}
