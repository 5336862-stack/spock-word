"""
Модуль: ui_crossword/lang_picker.py
Назначение: Независимый виджет выбора языка с векторными флагами (для лёгкой перепарковки между экранами).
"""
import flet as ft
from ui_crossword.state import CW_STATE
from ui_crossword.i18n_cw import tr
from ui_crossword.widgets_cw import build_flag_icon

LANG_OPTIONS = [
    ("ru", "Русский"),
    ("en", "English"),
    ("it", "Italiano"),
]

def build_lang_picker_block(page: ft.Page, lang: str, mult: float, on_changed=None) -> ft.Column:
    row = ft.Row(spacing=5)

    def _rebuild():
        cur_l = CW_STATE.get("lang", "ru")
        row.controls = [
            ft.Container(
                content=ft.Row([
                    build_flag_icon(code),
                    ft.Text(lbl, size=int(11 * mult), weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE if code == cur_l else ft.Colors.BLUE_900),
                ], spacing=6, alignment=ft.MainAxisAlignment.CENTER, tight=True),
                padding=ft.Padding.symmetric(horizontal=6, vertical=6), border_radius=8,
                expand=True, alignment=ft.Alignment.CENTER,
                bgcolor=ft.Colors.BLUE_700 if code == cur_l else ft.Colors.BLUE_100,
                border=ft.Border.all(1.5 if code == cur_l else 1, ft.Colors.BLUE_400),
                ink=True, on_click=lambda _, c=code: _pick(c),
            ) for code, lbl in LANG_OPTIONS
        ]

    def _pick(code: str):
        CW_STATE["lang"] = code
        _rebuild()
        if on_changed:
            on_changed()
        page.update()

    _rebuild()
    return ft.Column([
        ft.Text(tr(lang, "set_lang"), size=int(12 * mult), weight=ft.FontWeight.BOLD),
        row,
    ], spacing=5)
