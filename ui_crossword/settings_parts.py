"""
Модуль: ui_crossword/settings_parts.py
Назначение: Визуальные виджеты для окна Настроек (мини-макеты тем, плашки выбора и подвал контактов).
"""
import flet as ft
from ui_crossword.state import CW_STATE, AUTHOR_CONTACTS
from ui_crossword.i18n_cw import tr
from ui_crossword.widgets_cw import open_ext_url
from ui_crossword.share_dialog import open_share_dialog

def make_pill(label: str, is_sel: bool, bg_on: str, bg_off: str, fg_off: str, brd: str, mult: float, on_click, expand: bool = False) -> ft.Container:
    return ft.Container(
        content=ft.Text(label, size=int(11 * mult), weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE if is_sel else fg_off, text_align=ft.TextAlign.CENTER),
        padding=ft.Padding.symmetric(horizontal=6, vertical=6), border_radius=8,
        expand=expand, alignment=ft.Alignment.CENTER if expand else None,
        bgcolor=bg_on if is_sel else bg_off,
        border=ft.Border.all(1.5 if is_sel else 1, brd),
        ink=True, on_click=on_click,
    )

def make_theme_swatch(t_key: str, cfg: dict, is_sel: bool, on_pick) -> ft.Container:
    return ft.Container(
        width=40, height=56, padding=4, border_radius=8, bgcolor=cfg["page_bg"],
        border=ft.Border.all(2.5 if is_sel else 1, cfg["accent"] if is_sel else ft.Colors.GREY_500),
        ink=True, on_click=lambda _: on_pick(t_key),
        content=ft.Container(
            bgcolor=cfg["frame_bg"], border_radius=5, padding=3,
            content=ft.Column([
                ft.Container(height=6, bgcolor=cfg["accent"], border_radius=2),
                ft.Container(height=15, bgcolor=cfg["card_bg"], border_radius=3, border=ft.Border.all(0.8, cfg["accent"])),
                ft.Row([ft.Container(height=7, bgcolor=cfg["accent"], border_radius=2, expand=True), ft.Container(height=7, bgcolor=cfg["card_bg"], border_radius=2, expand=True)], spacing=2),
            ], spacing=3, alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
        ),
    )

def build_settings_footer(page: ft.Page, lang: str, mult: float, on_open_mail, session) -> ft.Row:
    def _badge(ico, bg: str, tip: str, cb):
        return ft.Container(content=ft.Icon(ico, size=15, color=ft.Colors.WHITE), width=28, height=28, alignment=ft.Alignment.CENTER, bgcolor=bg, border_radius=7, tooltip=tip, ink=True, on_click=cb)

    mail_btn = ft.Container(
        content=ft.Row([ft.Icon(ft.Icons.MAIL_OUTLINE, size=14, color=ft.Colors.WHITE), ft.Text(tr(lang, "author"), size=int(11 * mult), weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE)], spacing=4, tight=True),
        padding=ft.Padding.symmetric(horizontal=8, vertical=6), border_radius=8, bgcolor=ft.Colors.BLUE_GREY_700,
        ink=True, on_click=lambda _: (page.pop_dialog(), on_open_mail()),
    )
    soc = [
        _badge(ft.Icons.SHARE, "#10B981", tr(lang, "sh_title"), lambda _: (page.pop_dialog(), open_share_dialog(page, session))),
        _badge(ft.Icons.CHAT_BUBBLE_OUTLINE, "#4F46E5", "MAX", lambda _: open_ext_url(page, AUTHOR_CONTACTS["max"])),
        _badge(ft.Icons.SEND, "#24A1DE", "Telegram", lambda _: open_ext_url(page, AUTHOR_CONTACTS["tg"])),
        _badge(ft.Icons.PHONE, "#25D366", "WhatsApp", lambda _: open_ext_url(page, AUTHOR_CONTACTS["wa"])),
        _badge(ft.Icons.PERSON, "#EE8208", "OK", lambda _: open_ext_url(page, AUTHOR_CONTACTS["ok"])),
    ]
    return ft.Row([mail_btn, ft.Row(soc, spacing=3)], alignment=ft.MainAxisAlignment.SPACE_BETWEEN)
