"""
Модуль: ui_crossword/settings_dialog.py
Назначение: «Матрёшка настроек»: плотная сетка тем, 5 визуальных тем, шкала шрифта до 1.85x, TTS-озвучка и связь с автором.
"""
import flet as ft
from ui_crossword.state import CW_STATE, THEMES_GALLERY, PRESETS_CONFIG, AUTHOR_CONTACTS
from ui_crossword.i18n_cw import tr
from ui_crossword.widgets_cw import open_ext_url
from ui_crossword.board_modes import _font_mult
from crossword_engine.spont_repo import SLANG_STYLES, get_available_topics

def _theme_swatch(t_key: str, cfg: dict, is_sel: bool, on_pick) -> ft.Container:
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

def open_settings_matryoshka(page: ft.Page, on_apply, on_open_mail):
    lang, is_mob, mult = CW_STATE["lang"], CW_STATE["is_mobile"], _font_mult()
    w = min(page.width - 28, 360) if (is_mob and page.width) else (330 if is_mob else 430)
    topics_dict = get_available_topics(lang)
    sel_topics = set(CW_STATE.get("selected_topics", []))

    def pick_preset(e):
        pk = e.control.value
        CW_STATE.update({"preset_key": pk, "slang_key": PRESETS_CONFIG.get(pk, PRESETS_CONFIG["mocking"])["slang"]})
        custom_box.visible, slang_dd.value = (pk == "custom"), CW_STATE["slang_key"]
        page.update()

    font_row_holder = ft.Row(spacing=4)

    def _rebuild_font_pills():
        cur_p = int(CW_STATE.get("font_pct", 50))
        font_row_holder.controls = [
            ft.Container(
                content=ft.Text(f"{p}%", size=int(11 * mult), weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE if p == cur_p else None),
                padding=ft.Padding.symmetric(horizontal=5, vertical=5), border_radius=8, expand=True, alignment=ft.Alignment.CENTER,
                bgcolor=ft.Colors.GREEN_700 if p == cur_p else ft.Colors.SURFACE_CONTAINER_HIGH,
                border=ft.Border.all(1, ft.Colors.GREEN_400 if p == cur_p else ft.Colors.OUTLINE_VARIANT),
                ink=True, on_click=lambda _, v=p: (CW_STATE.update({"font_pct": v}), _rebuild_font_pills(), page.update()),
            ) for p in (0, 25, 50, 75, 100)
        ]

    _rebuild_font_pills()
    themes_row, topics_wrap = ft.Row(spacing=6, alignment=ft.MainAxisAlignment.SPACE_BETWEEN), ft.Row(wrap=True, spacing=5, run_spacing=5)

    def _rebuild_themes():
        cur_t = CW_STATE.get("theme_key", "bright_color")
        themes_row.controls = [_theme_swatch(k, v, k == cur_t, lambda tk: (CW_STATE.update({"theme_key": tk}), _rebuild_themes(), page.update())) for k, v in THEMES_GALLERY.items()]

    def _rebuild_topics():
        topics_wrap.controls = [
            ft.Container(
                content=ft.Text(f"{'✓ ' if tk in sel_topics else ''}{lbl}", size=int(11 * mult), weight=ft.FontWeight.W_600, color=ft.Colors.WHITE if tk in sel_topics else None),
                padding=ft.Padding.symmetric(horizontal=8, vertical=4), border_radius=7,
                bgcolor=ft.Colors.INDIGO_700 if tk in sel_topics else ft.Colors.SURFACE_CONTAINER_HIGH,
                border=ft.Border.all(1, ft.Colors.INDIGO_400 if tk in sel_topics else ft.Colors.OUTLINE_VARIANT),
                ink=True, on_click=lambda _, k=tk: (sel_topics.remove(k) if k in sel_topics else sel_topics.add(k), CW_STATE.update({"selected_topics": list(sel_topics)}), _rebuild_topics(), page.update()),
            ) for tk, lbl in topics_dict.items()
        ]

    _rebuild_themes()
    _rebuild_topics()

    mode_radios = ft.RadioGroup(
        value=CW_STATE.get("game_mode", "classic"), on_change=lambda e: CW_STATE.update({"game_mode": e.control.value}),
        content=ft.Row([ft.Radio(value="classic", label=f"🧩 {tr(lang, 'mode_classic')}"), ft.Radio(value="inverted", label=f"🔄 {tr(lang, 'mode_inverted')}"), ft.Radio(value="ortho", label=f"✍️ {tr(lang, 'mode_ortho')}")], wrap=True, spacing=2),
    )
    tts_row = ft.Row([ft.Text(f"🗣️ {tr(lang, 'set_tts')}", size=int(12 * mult), expand=True), ft.Switch(value=CW_STATE.get("tts_on", False), on_change=lambda e: CW_STATE.update({"tts_on": e.control.value}))])
    sound_row = ft.Row([ft.Text(f"🔊 {tr(lang, 'set_sound')}", size=int(12 * mult), expand=True), ft.Switch(value=CW_STATE.get("voice_on", False), on_change=lambda e: CW_STATE.update({"voice_on": e.control.value}))])
    timer_row = ft.Row([ft.Text(f"⏱️ {tr(lang, 'set_timer')}", size=int(12 * mult), expand=True), ft.Switch(value=CW_STATE.get("show_timer", False), on_change=lambda e: CW_STATE.update({"show_timer": e.control.value}))])
    preset_radios = ft.RadioGroup(value=CW_STATE["preset_key"], on_change=pick_preset, content=ft.Column([ft.Radio(value=k, label=tr(lang, f"pre_{k}")) for k in PRESETS_CONFIG], spacing=0))
    slang_dd = ft.Dropdown(label=tr(lang, "set_slang"), value=CW_STATE["slang_key"], options=[ft.dropdown.Option(k, v.get(lang, v["ru"])) for k, v in SLANG_STYLES.items()], on_select=lambda e: CW_STATE.update({"slang_key": e.control.value}))
    custom_box = ft.Container(content=ft.Column([ft.Text(tr(lang, "set_fine"), size=int(12 * mult), weight=ft.FontWeight.BOLD, color=ft.Colors.AMBER_300), slang_dd, ft.Text(tr(lang, "set_lock"), size=int(11 * mult), color=ft.Colors.GREY_500)], spacing=4), visible=(CW_STATE["preset_key"] == "custom"), padding=8, bgcolor=ft.Colors.SURFACE_CONTAINER_LOW, border_radius=8)

    socials = [ft.Container(content=ft.Text(c, size=10, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE), padding=ft.Padding.symmetric(horizontal=7, vertical=5), bgcolor=ft.Colors.INDIGO_700, border_radius=7, ink=True, on_click=lambda _, u=u: open_ext_url(page, u)) for c, u in [("MAX", AUTHOR_CONTACTS["max"]), ("TG", AUTHOR_CONTACTS["tg"]), ("WA", AUTHOR_CONTACTS["wa"]), ("ОК", AUTHOR_CONTACTS["ok"])]]
    comm_footer = ft.Row([ft.OutlinedButton(content=ft.Row([ft.Icon(ft.Icons.MAIL_OUTLINE, size=14), ft.Text(tr(lang, "author"), size=int(11 * mult))], spacing=4), on_click=lambda _: (page.pop_dialog(), on_open_mail())), ft.Row(socials, spacing=3)], alignment=ft.MainAxisAlignment.SPACE_BETWEEN)
    done_mob_btn = ft.Container(content=ft.Text(tr(lang, "done"), size=int(14 * mult), weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE), height=44, alignment=ft.Alignment.CENTER, bgcolor=ft.Colors.GREEN_700, border_radius=10, visible=is_mob, ink=True, on_click=lambda _: (page.pop_dialog(), on_apply()))

    body_col = ft.Column([
        ft.Text(tr(lang, "set_mode"), size=int(12 * mult), weight=ft.FontWeight.BOLD), mode_radios,
        ft.Text(tr(lang, "set_font"), size=int(12 * mult), weight=ft.FontWeight.BOLD), font_row_holder,
        ft.Text(tr(lang, "set_theme"), size=int(12 * mult), weight=ft.FontWeight.BOLD), themes_row,
        tts_row, sound_row, timer_row,
        ft.Text(tr(lang, "set_topics"), size=int(12 * mult), weight=ft.FontWeight.BOLD), topics_wrap,
        preset_radios, custom_box, comm_footer, done_mob_btn,
    ], tight=not is_mob, spacing=5, scroll=ft.ScrollMode.AUTO, expand=is_mob)

    dlg = ft.AlertDialog(
        modal=is_mob, on_dismiss=lambda _: on_apply(),
        inset_padding=ft.Padding.all(10) if is_mob else ft.Padding.symmetric(horizontal=40, vertical=20),
        title=ft.Text(tr(lang, "set_title"), size=int(15 * mult), weight=ft.FontWeight.BOLD),
        content=ft.Container(width=w, height=(page.height - 110) if (is_mob and page.height) else None, content=body_col),
    )
    page.show_dialog(dlg)

def open_author_envelope(page: ft.Page, on_send_cb):
    lang, is_mob, mult = CW_STATE["lang"], CW_STATE["is_mobile"], _font_mult()
    w = min(page.width - 36, 340) if (is_mob and page.width) else 380
    msg_field = ft.TextField(label=tr(lang, "author"), multiline=True, min_lines=3, max_lines=4)
    dlg = ft.AlertDialog(
        modal=True, inset_padding=ft.Padding.all(10) if is_mob else ft.Padding.symmetric(horizontal=40, vertical=24),
        title=ft.Row([ft.Icon(ft.Icons.MAIL_OUTLINE, color=ft.Colors.AMBER_300), ft.Text(tr(lang, "author"), size=int(15 * mult))]),
        content=ft.Container(width=w, content=ft.Column([ft.Text(AUTHOR_CONTACTS["email"], size=int(12 * mult), color=ft.Colors.AMBER_200), msg_field], tight=True)),
        actions=[ft.TextButton(content=ft.Text(tr(lang, "close")), on_click=lambda _: page.pop_dialog()), ft.Button(content=ft.Text(tr(lang, "done"), color=ft.Colors.WHITE), bgcolor=ft.Colors.GREEN_700, on_click=lambda _: (page.pop_dialog(), on_send_cb(msg_field.value.strip())) if len(msg_field.value.strip()) >= 3 else None)],
    )
    page.show_dialog(dlg)
