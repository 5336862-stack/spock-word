"""
Модуль: ui_crossword/share_dialog.py
Назначение: Диалог «Поделиться с друзьями» (9 поводов + свой текст) с вызовом системной шторки Android или буфера обмена.
"""
import sys
import subprocess
import flet as ft
from ui_crossword.state import CW_STATE
from ui_crossword.i18n_cw import tr
from ui_crossword.board_modes import _font_mult

PORTAL_URL = "https://coperpetuum.ru"

def _trigger_system_share(page: ft.Page, text: str, lang: str):
    if sys.platform.startswith("linux"):
        try:
            from jnius import autoclass
            Intent = autoclass("android.content.Intent")
            String = autoclass("java.lang.String")
            PythonActivity = autoclass("org.kivy.android.PythonActivity")
            intent = Intent(Intent.ACTION_SEND)
            intent.setType("text/plain")
            intent.putExtra(Intent.EXTRA_TEXT, String(text))
            chooser = Intent.createChooser(intent, String(tr(lang, "sh_title")))
            PythonActivity.mActivity.startActivity(chooser)
            return
        except Exception:
            pass
    try:
        if sys.platform == "win32":
            subprocess.run(["clip"], input=text.encode("utf-16le"), check=True)
        elif sys.platform == "darwin":
            subprocess.run(["pbcopy"], input=text.encode("utf-8"), check=True)
        else:
            subprocess.run(["xclip", "-selection", "clipboard"], input=text.encode("utf-8"), check=True)
    except Exception:
        pass
    page.show_dialog(ft.SnackBar(content=ft.Text(tr(lang, "sh_copied"), size=12), bgcolor=ft.Colors.GREEN_800))

def _build_share_payload(kind: str, lang: str, session, custom_note: str) -> str:
    bal = CW_STATE.get("balance_mfo", 0.0)
    slang_prop = CW_STATE.get("custom_slang_proposal", {}).get("name", "")
    card = getattr(session, "current_card", {}) if session and not getattr(session, "is_finished", True) else {}
    word = card.get("word", "РЕЗОНАНС")
    clue = card.get("clue", "")
    fake = card.get("fake_clue", "")

    templates = {
        "link": tr(lang, "sh_txt_link", url=PORTAL_URL),
        "card": tr(lang, "sh_txt_card", clue=clue or word, word=word, url=PORTAL_URL),
        "mfo": tr(lang, "sh_txt_mfo", bal=bal, url=PORTAL_URL),
        "slang": tr(lang, "sh_txt_slang", name=slang_prop or tr(lang, "slang_default"), url=PORTAL_URL),
        "custom": f"{custom_note.strip()}\n\n{PORTAL_URL}" if custom_note.strip() else tr(lang, "sh_txt_link", url=PORTAL_URL),
        "ortho": tr(lang, "sh_txt_ortho", url=PORTAL_URL),
        "duel": tr(lang, "sh_txt_duel", word=word, a=clue, b=fake, url=PORTAL_URL),
        "mb": tr(lang, "sh_txt_mb", bal=bal, url=PORTAL_URL),
        "quote": tr(lang, "sh_txt_quote", word=word, clue=clue or word, url=PORTAL_URL),
    }
    return templates.get(kind, templates["link"])

def open_share_dialog(page: ft.Page, session=None):
    lang, is_mob, mult = CW_STATE["lang"], CW_STATE["is_mobile"], _font_mult()
    w = min(page.width - 28, 360) if (is_mob and page.width) else 420
    note_tf = ft.TextField(label=tr(lang, "sh_custom_lbl"), multiline=True, min_lines=2, max_lines=3, text_size=int(12 * mult))

    items = [
        ("link", "📲"), ("card", "📸"), ("mfo", "💰"), ("slang", "✨"),
        ("ortho", "✍️"), ("duel", "⚔️"), ("mb", "🎵"), ("quote", "🧠"),
    ]

    def _send(kind: str):
        txt = _build_share_payload(kind, lang, session, note_tf.value)
        page.pop_dialog()
        _trigger_system_share(page, txt, lang)

    grid = ft.Row(wrap=True, spacing=6, run_spacing=6, controls=[
        ft.Container(
            content=ft.Text(f"{ico} {tr(lang, f'sh_opt_{k}')}", size=int(11 * mult), weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE),
            padding=ft.Padding.symmetric(horizontal=9, vertical=7), border_radius=8,
            bgcolor=ft.Colors.INDIGO_700, border=ft.Border.all(1, ft.Colors.INDIGO_300),
            ink=True, on_click=lambda _, key=k: _send(key),
        ) for k, ico in items
    ])

    custom_row = ft.Column([
        note_tf,
        ft.Button(
            content=ft.Text(f"✍️ {tr(lang, 'sh_opt_custom')}", size=int(12 * mult), color=ft.Colors.WHITE, weight=ft.FontWeight.BOLD),
            bgcolor=ft.Colors.GREEN_700, on_click=lambda _: _send("custom"),
        ),
    ], spacing=6, horizontal_alignment=ft.CrossAxisAlignment.STRETCH)

    body = ft.Column([grid, ft.Divider(height=1), custom_row], tight=True, spacing=8, scroll=ft.ScrollMode.AUTO)
    dlg = ft.AlertDialog(
        modal=is_mob,
        inset_padding=ft.Padding.all(10) if is_mob else ft.Padding.symmetric(horizontal=40, vertical=24),
        title=ft.Text(f"📤 {tr(lang, 'sh_title')}", size=int(15 * mult), weight=ft.FontWeight.BOLD),
        content=ft.Container(width=w, content=body),
        actions=[ft.TextButton(content=ft.Text(tr(lang, "close")), on_click=lambda _: page.pop_dialog())],
    )
    page.show_dialog(dlg)
