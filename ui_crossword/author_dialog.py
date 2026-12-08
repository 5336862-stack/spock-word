"""
Модуль: ui_crossword/author_dialog.py
Назначение: Контрастный диалог отправки письма автору проекта на vgu24@mail.ru.
"""
from urllib.parse import quote
import flet as ft
from ui_crossword.state import CW_STATE, AUTHOR_CONTACTS
from ui_crossword.i18n_cw import tr
from ui_crossword.widgets_cw import open_ext_url
from ui_crossword.board_modes import _font_mult

def open_author_envelope(page: ft.Page, on_send_cb):
    lang, is_mob, mult = CW_STATE["lang"], CW_STATE["is_mobile"], _font_mult()
    w = min(page.width - 36, 340) if (is_mob and page.width) else 380
    msg_field = ft.TextField(label=tr(lang, "author"), multiline=True, min_lines=3, max_lines=4)

    def _send_mail(_):
        txt = msg_field.value.strip()
        if len(txt) < 3:
            return
        subj = quote("Spock-Word — Сообщение Автору")
        body = quote(f"{txt}\n\n---\nID: {CW_STATE.get('user_id', '')}")
        open_ext_url(page, f"mailto:{AUTHOR_CONTACTS['email']}?subject={subj}&body={body}")
        page.pop_dialog()
        on_send_cb(txt)

    dlg = ft.AlertDialog(
        modal=True,
        inset_padding=ft.Padding.all(10) if is_mob else ft.Padding.symmetric(horizontal=40, vertical=24),
        title=ft.Row([ft.Icon(ft.Icons.MAIL_OUTLINE), ft.Text(tr(lang, "author"), size=int(15 * mult), weight=ft.FontWeight.BOLD)]),
        content=ft.Container(width=w, content=ft.Column([ft.Text(AUTHOR_CONTACTS["email"], size=int(13 * mult), weight=ft.FontWeight.BOLD), msg_field], tight=True, spacing=8)),
        actions=[
            ft.TextButton(content=ft.Text(tr(lang, "close")), on_click=lambda _: page.pop_dialog()),
            ft.Button(content=ft.Text(tr(lang, "slang_send"), color=ft.Colors.WHITE, weight=ft.FontWeight.BOLD), bgcolor=ft.Colors.GREEN_700, on_click=_send_mail),
        ],
    )
    page.show_dialog(dlg)
