"""
Модуль: ui_crossword/settings_dialog.py
Назначение: «Матрёшка настроек» (полноэкранная на мобильных) с динамическими темами, шрифтом A-/A+ и Конвертиком Автору.
"""
import flet as ft
from ui_crossword.state import CW_STATE, THEMES_GALLERY, PRESETS_CONFIG, AUTHOR_CONTACTS
from ui_crossword.i18n_cw import tr
from crossword_engine.spont_repo import SLANG_STYLES, get_available_topics

def _adaptive_switch(label_text: str, value: bool, on_change) -> ft.Row:
    return ft.Row([ft.Text(label_text, size=12, expand=True), ft.Switch(value=value, on_change=on_change)], alignment=ft.MainAxisAlignment.SPACE_BETWEEN, vertical_alignment=ft.CrossAxisAlignment.CENTER)

def open_settings_matryoshka(page: ft.Page, on_apply):
    lang, is_mob = CW_STATE["lang"], CW_STATE["is_mobile"]
    w = (page.width - 24) if (is_mob and page.width) else (340 if is_mob else 420)
    topics_dict = get_available_topics(lang)
    sel_topics = set(CW_STATE.get("selected_topics", []))
    scale_lbl = ft.Text(f"{int(CW_STATE['font_scale'] * 100)}%", size=12, weight=ft.FontWeight.BOLD)

    def change_font(delta: float):
        nv = round(min(1.4, max(0.9, CW_STATE["font_scale"] + delta)), 1)
        CW_STATE["font_scale"] = nv
        scale_lbl.value = f"{int(nv * 100)}%"
        page.update()

    def toggle_topic(tk: str, checked: bool):
        sel_topics.add(tk) if checked else sel_topics.discard(tk)
        CW_STATE["selected_topics"] = list(sel_topics)

    def pick_preset(e):
        pk = e.control.value
        cfg = PRESETS_CONFIG.get(pk, PRESETS_CONFIG["mocking"])
        CW_STATE.update({"preset_key": pk, "slang_key": cfg["slang"], "show_timer": cfg["show_timer"], "voice_on": cfg["voice"]})
        custom_box.visible = (pk == "custom")
        slang_dd.value, timer_row.controls[1].value, sound_row.controls[1].value = cfg["slang"], cfg["show_timer"], cfg["voice"]
        page.update()

    mode_radios = ft.RadioGroup(
        value=CW_STATE.get("game_mode", "classic"), on_change=lambda e: CW_STATE.update({"game_mode": e.control.value}),
        content=ft.Row([ft.Radio(value="classic", label=f"🧩 {tr(lang, 'mode_classic')}"), ft.Radio(value="inverted", label=f"🔄 {tr(lang, 'mode_inverted')}"), ft.Radio(value="ortho", label=f"✍️ {tr(lang, 'mode_ortho')}")], wrap=True, spacing=4),
    )
    font_row = ft.Row([ft.Text(tr(lang, "set_font"), size=12, expand=True), ft.OutlinedButton(content=ft.Text("A-", size=11), on_click=lambda _: change_font(-0.1)), scale_lbl, ft.OutlinedButton(content=ft.Text("A+", size=11), on_click=lambda _: change_font(0.1))], spacing=6, vertical_alignment=ft.CrossAxisAlignment.CENTER)
    topic_checks = ft.Row([ft.Checkbox(label=lbl, value=(tk in sel_topics), on_change=lambda e, k=tk: toggle_topic(k, e.control.value)) for tk, lbl in topics_dict.items()], wrap=True, spacing=2)
    preset_radios = ft.RadioGroup(value=CW_STATE["preset_key"], on_change=pick_preset, content=ft.Column([ft.Radio(value=k, label=tr(lang, f"pre_{k}")) for k in PRESETS_CONFIG], spacing=0))
    slang_dd = ft.Dropdown(label=tr(lang, "set_slang"), value=CW_STATE["slang_key"], options=[ft.dropdown.Option(k, v.get(lang, v["ru"])) for k, v in SLANG_STYLES.items()], on_select=lambda e: CW_STATE.update({"slang_key": e.control.value}))
    theme_dd = ft.Dropdown(label=tr(lang, "set_theme"), value=CW_STATE["theme_key"], options=[ft.dropdown.Option(k, tr(lang, f"thm_{k}")) for k in THEMES_GALLERY], on_select=lambda e: CW_STATE.update({"theme_key": e.control.value}))
    timer_row = _adaptive_switch(tr(lang, "set_timer"), CW_STATE["show_timer"], lambda e: CW_STATE.update({"show_timer": e.control.value}))
    sound_row = _adaptive_switch(tr(lang, "set_sound"), CW_STATE.get("voice_on", True), lambda e: CW_STATE.update({"voice_on": e.control.value}))
    custom_box = ft.Container(content=ft.Column([ft.Text(tr(lang, "set_fine"), size=12, weight=ft.FontWeight.BOLD, color=ft.Colors.AMBER_300), slang_dd, timer_row, sound_row, ft.Text(tr(lang, "set_lock"), size=11, color=ft.Colors.GREY_500)], spacing=8), visible=(CW_STATE["preset_key"] == "custom"), padding=10, bgcolor=ft.Colors.SURFACE_CONTAINER_LOW, border_radius=8)

    body_col = ft.Column([ft.Text(tr(lang, "set_mode"), size=12, weight=ft.FontWeight.BOLD), mode_radios, font_row, ft.Divider(height=1), ft.Text(tr(lang, "set_topics"), size=12, weight=ft.FontWeight.BOLD), topic_checks, ft.Divider(height=1), preset_radios, theme_dd, custom_box], tight=not is_mob, spacing=6, scroll=ft.ScrollMode.AUTO, expand=is_mob)
    dlg = ft.AlertDialog(
        modal=True, inset_padding=ft.Padding.all(6) if is_mob else ft.Padding.symmetric(horizontal=40, vertical=24),
        title=ft.Text(tr(lang, "set_title"), size=15, weight=ft.FontWeight.BOLD),
        content=ft.Container(width=w, height=(page.height - 130) if (is_mob and page.height) else None, content=body_col),
        actions=[ft.Button(content=ft.Text(tr(lang, "done"), color=ft.Colors.WHITE), bgcolor=ft.Colors.GREEN_700, on_click=lambda _: (page.pop_dialog(), on_apply()))],
    )
    page.show_dialog(dlg)

def open_author_envelope(page: ft.Page, on_send_cb):
    lang, is_mob = CW_STATE["lang"], CW_STATE["is_mobile"]
    w = (page.width - 36) if (is_mob and page.width) else 380
    msg_field = ft.TextField(label=tr(lang, "author"), multiline=True, min_lines=3, max_lines=4)
    dlg = ft.AlertDialog(
        modal=True, inset_padding=ft.Padding.all(10) if is_mob else ft.Padding.symmetric(horizontal=40, vertical=24),
        title=ft.Row([ft.Icon(ft.Icons.MAIL_OUTLINE, color=ft.Colors.AMBER_300), ft.Text(tr(lang, "author"), size=15)]),
        content=ft.Container(width=w, content=ft.Column([ft.Text(AUTHOR_CONTACTS["email"], size=12, color=ft.Colors.AMBER_200), msg_field], tight=True)),
        actions=[ft.TextButton(content=ft.Text(tr(lang, "close")), on_click=lambda _: page.pop_dialog()), ft.Button(content=ft.Text(tr(lang, "done"), color=ft.Colors.WHITE), bgcolor=ft.Colors.GREEN_700, on_click=lambda _: (page.pop_dialog(), on_send_cb(msg_field.value.strip())) if len(msg_field.value.strip()) >= 3 else None)],
    )
    page.show_dialog(dlg)
