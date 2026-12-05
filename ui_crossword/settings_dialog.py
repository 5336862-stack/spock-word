"""
Модуль: ui_crossword/settings_dialog.py
Назначение: «Матрёшка настроек» с динамическим списком тем, локализацией и Конвертиком Автору.
"""
import flet as ft
from ui_crossword.state import CW_STATE, THEMES_GALLERY, PRESETS_CONFIG, AUTHOR_CONTACTS
from ui_crossword.i18n_cw import tr
from crossword_engine.spont_repo import SLANG_STYLES, get_available_topics


def _adaptive_switch(label_text: str, value: bool, on_change) -> ft.Row:
    sw = ft.Switch(value=value, on_change=on_change)
    lbl = ft.Text(label_text, size=12, expand=True)
    return ft.Row([lbl, sw], alignment=ft.MainAxisAlignment.SPACE_BETWEEN, vertical_alignment=ft.CrossAxisAlignment.CENTER)


def open_settings_matryoshka(page: ft.Page, on_apply):
    lang = CW_STATE["lang"]
    w = 260 if CW_STATE["is_mobile"] else 420
    topics_dict = get_available_topics(lang)
    sel_topics = set(CW_STATE.get("selected_topics", []))

    def toggle_topic(tk: str, checked: bool):
        if checked:
            sel_topics.add(tk)
        else:
            sel_topics.discard(tk)
        CW_STATE["selected_topics"] = list(sel_topics)

    def pick_preset(e):
        pk = e.control.value
        cfg = PRESETS_CONFIG.get(pk, PRESETS_CONFIG["mocking"])
        CW_STATE.update({"preset_key": pk, "slang_key": cfg["slang"], "show_timer": cfg["show_timer"], "voice_on": cfg["voice"], "font_scale": cfg["font_scale"]})
        custom_box.visible = (pk == "custom")
        slang_dd.value = cfg["slang"]
        timer_row.controls[1].value = cfg["show_timer"]
        sound_row.controls[1].value = cfg["voice"]
        page.update()

    inverted_row = _adaptive_switch(tr(lang, "set_inv"), CW_STATE.get("inverted_mode", False), lambda e: CW_STATE.update({"inverted_mode": e.control.value}))
    topic_checks = ft.Row(
        [ft.Checkbox(label=lbl, value=(tk in sel_topics), on_change=lambda e, k=tk: toggle_topic(k, e.control.value)) for tk, lbl in topics_dict.items()],
        wrap=True, spacing=2,
    )
    topics_block = ft.Column([ft.Text(tr(lang, "set_topics"), size=12, weight=ft.FontWeight.BOLD), topic_checks], spacing=2)

    preset_radios = ft.RadioGroup(
        value=CW_STATE["preset_key"], on_change=pick_preset,
        content=ft.Column([ft.Radio(value=k, label=v["label"]) for k, v in PRESETS_CONFIG.items()], spacing=0),
    )
    slang_dd = ft.Dropdown(label=tr(lang, "set_slang"), value=CW_STATE["slang_key"], options=[ft.dropdown.Option(k, v.get(lang, v["ru"])) for k, v in SLANG_STYLES.items()], on_select=lambda e: CW_STATE.update({"slang_key": e.control.value}))
    theme_dd = ft.Dropdown(label=tr(lang, "set_theme"), value=CW_STATE["theme_key"], options=[ft.dropdown.Option(k, v["label"]) for k, v in THEMES_GALLERY.items()], on_select=lambda e: CW_STATE.update({"theme_key": e.control.value}))
    timer_row = _adaptive_switch(tr(lang, "set_timer"), CW_STATE["show_timer"], lambda e: CW_STATE.update({"show_timer": e.control.value}))
    sound_row = _adaptive_switch(tr(lang, "set_sound"), CW_STATE.get("voice_on", True), lambda e: CW_STATE.update({"voice_on": e.control.value}))

    custom_box = ft.Container(
        content=ft.Column([ft.Text(tr(lang, "set_fine"), size=12, weight=ft.FontWeight.BOLD, color=ft.Colors.AMBER_300), slang_dd, timer_row, sound_row, ft.Text(tr(lang, "set_lock"), size=11, color=ft.Colors.GREY_500)], spacing=8),
        visible=(CW_STATE["preset_key"] == "custom"), padding=10, bgcolor=ft.Colors.SURFACE_CONTAINER_LOW, border_radius=8,
    )

    dlg = ft.AlertDialog(
        modal=True, title=ft.Text(tr(lang, "set_title"), size=15, weight=ft.FontWeight.BOLD),
        content=ft.Container(width=w, content=ft.Column([inverted_row, ft.Divider(height=1), topics_block, ft.Divider(height=1), preset_radios, theme_dd, custom_box], tight=True, spacing=6, scroll=ft.ScrollMode.AUTO)),
        actions=[ft.Button(content=ft.Text(tr(lang, "done"), color=ft.Colors.WHITE), bgcolor=ft.Colors.GREEN_700, on_click=lambda _: (page.pop_dialog(), on_apply()))],
    )
    page.show_dialog(dlg)


def open_author_envelope(page: ft.Page, on_send_cb):
    lang = CW_STATE["lang"]
    msg_field = ft.TextField(label=tr(lang, "author"), multiline=True, min_lines=3, max_lines=4)
    dlg = ft.AlertDialog(
        modal=True, title=ft.Row([ft.Icon(ft.Icons.MAIL_OUTLINE, color=ft.Colors.AMBER_300), ft.Text(tr(lang, "author"), size=15)]),
        content=ft.Container(width=260 if CW_STATE["is_mobile"] else 380, content=ft.Column([ft.Text(AUTHOR_CONTACTS["email"], size=12, color=ft.Colors.AMBER_200), msg_field], tight=True)),
        actions=[
            ft.TextButton(content=ft.Text(tr(lang, "close")), on_click=lambda _: page.pop_dialog()),
            ft.Button(content=ft.Text(tr(lang, "done"), color=ft.Colors.WHITE), bgcolor=ft.Colors.GREEN_700, on_click=lambda _: (page.pop_dialog(), on_send_cb(msg_field.value.strip())) if len(msg_field.value.strip()) >= 3 else None),
        ],
    )
    page.show_dialog(dlg)
