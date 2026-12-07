"""
Модуль: ui_crossword/state.py
Назначение: Состояние интерфейса Спок-Ворда и 5 контрастных тем оформления с точными цветами текста и витрины.
"""
import flet as ft

THEMES_GALLERY = {
    "dark": {
        "mode": ft.ThemeMode.DARK,
        "page_bg": "#121417",
        "frame_bg": "#1E2229",
        "accent": "#38BDF8",
        "card_bg": "#2A303C",
        "text_fg": "#F8FAFC",
        "muted_fg": "#94A3B8",
        "ad_bg": "#191C22",
        "ad_fg": "#CBD5E1",
        "ad_brd": "#475569",
    },
    "dim_color": {
        "mode": ft.ThemeMode.DARK,
        "page_bg": "#13112E",
        "frame_bg": "#1E1B4B",
        "accent": "#FBBF24",
        "card_bg": "#312E81",
        "text_fg": "#FFFFFF",
        "muted_fg": "#C7D2FE",
        "ad_bg": "#19163D",
        "ad_fg": "#E0E7FF",
        "ad_brd": "#6366F1",
    },
    "mid_color": {
        "mode": ft.ThemeMode.LIGHT,
        "page_bg": "#CCFBF1",
        "frame_bg": "#F0FDFA",
        "accent": "#0F766E",
        "card_bg": "#FFFFFF",
        "text_fg": "#134E4A",
        "muted_fg": "#475569",
        "ad_bg": "#E6FFFA",
        "ad_fg": "#115E59",
        "ad_brd": "#94A3B8",
    },
    "bright_color": {
        "mode": ft.ThemeMode.LIGHT,
        "page_bg": "#FDE68A",
        "frame_bg": "#FFFBEB",
        "accent": "#C2410C",
        "card_bg": "#FFFFFF",
        "text_fg": "#1C1917",
        "muted_fg": "#57534E",
        "ad_bg": "#FEF9C3",
        "ad_fg": "#78350F",
        "ad_brd": "#A8A29E",
    },
    "light": {
        "mode": ft.ThemeMode.LIGHT,
        "page_bg": "#E2E8F0",
        "frame_bg": "#FFFFFF",
        "accent": "#1D4ED8",
        "card_bg": "#F1F5F9",
        "text_fg": "#0F172A",
        "muted_fg": "#475569",
        "ad_bg": "#F8FAFC",
        "ad_fg": "#334155",
        "ad_brd": "#CBD5E1",
    },
}

PRESETS_CONFIG = {
    "youth": {"slang": "youth"},
    "business": {"slang": "business"},
    "romantic": {"slang": "romantic"},
    "mocking": {"slang": "mocking"},
    "custom": {"slang": "mocking"},
}

CW_STATE = {
    "lang": "ru",
    "game_mode": "classic",
    "theme_key": "bright_color",
    "preset_key": "mocking",
    "slang_key": "mocking",
    "selected_topics": [],
    "seen_ids": set(),
    "show_timer": False,
    "voice_on": False,
    "tts_on": False,
    "font_pct": 50,
    "is_mobile": False,
    "balance_mfo": 0.0,
    "user_id": "u_local",
    "recovery_seed": "аккорд-ветер-волна-голос-струна-ритм",
    "feedback_ok": True,
    "feedback_key": "msg_start",
    "feedback_kw": {},
    "step_lock": None,
    "step_ok": None,
}

AUTHOR_CONTACTS = {
    "email": "author@coperpetuum.ru",
    "max": "https://max.ru",
    "tg": "https://t.me",
    "wa": "https://wa.me",
    "ok": "https://ok.ru",
}
