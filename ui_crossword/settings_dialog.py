"""
Модуль: ui_crossword/settings_dialog.py
Назначение: Сборка диалога Настроек (кнопка «Сохранить» в шапке, порядок блоков и вызов мастера сленга).
"""
import flet as ft
from ui_crossword.state import CW_STATE, THEMES_GALLERY, PRESETS_CONFIG
from ui_crossword.i18n_cw import tr
from ui_crossword.board_modes import _font_mult
from ui_crossword.slang_vote import build_custom_slang_wizard
from ui_crossword.settings_parts import make_pill, make_theme_swatch, build_settings_footer
from crossword_engine.spont_repo import get_available_topics

def open_settings_matryoshka(page: ft.Page, on_apply, on_open_mail, session=None):
    lang, is_mob, mult = CW_STATE["lang"], CW_STATE["is_mobile"], _font_mult()
    w = min(page.width - 28, 360) if (is_mob and page.width) else (330 if is_mob else 430)
    topics_dict, sel_topics = get_available_topics(lang), set(CW_STATE.get("selected_topics", []))

    modes_col, topics_col, slangs_col = ft.Column(spacing=5), ft.Column(spacing=5), ft.Column(spacing=5)
    custom_holder = ft.Container()
    wizard_holder = ft.Container(visible=(CW_STATE["preset_key"] == "custom"))
    font_row, themes_row = ft.Row(spacing=4), ft.Row(spacing=6, alignment=ft.MainAxisAlignment.SPACE_BETWEEN)

    def _chunk_rows(pills: list[ft.Control], per_row: int) -> list[ft.Row]:
        return [ft.Row(pills[i:i + per_row], spacing=6) for i in range(0, len(pills), per_row)]

    def _refresh_all():
        cm, cp, ct, cpk = CW_STATE.get("game_mode", "classic"), int(CW_STATE.get("font_pct", 50)), CW_STATE.get("theme_key", "bright_color"), CW_STATE["preset_key"]
        m_pills = [make_pill(f"{ico} {tr(lang, f'mode_{m}')}", m == cm, ft.Colors.PURPLE_700, ft.Colors.PURPLE_100, ft.Colors.PURPLE_900, ft.Colors.PURPLE_400, mult, lambda _, x=m: (CW_STATE.update({"game_mode": x}), _refresh_all(), page.update()), True) for m, ico in (("classic", "🧩"), ("inverted", "🔄"), ("ortho", "✍️"))]
        modes_col.controls = _chunk_rows(m_pills, 3)

        t_pills = [make_pill(f"{'✓ ' if k in sel_topics else ''}{lbl}", k in sel_topics, ft.Colors.INDIGO_700, ft.Colors.INDIGO_100, ft.Colors.INDIGO_900, ft.Colors.INDIGO_400, mult, lambda _, x=k: (sel_topics.remove(x) if x in sel_topics else sel_topics.add(x), CW_STATE.update({"selected_topics": list(sel_topics)}), _refresh_all(), page.update()), True) for k, lbl in topics_dict.items()]
        topics_col.controls = _chunk_rows(t_pills, 3)

        s_pills = [make_pill(tr(lang, f"pre_{k}"), k == cpk, ft.Colors.TEAL_700, ft.Colors.TEAL_100, ft.Colors.TEAL_900, ft.Colors.TEAL_400, mult, lambda _, x=k: _pick_slang(x), True) for k in ("youth", "business", "romantic", "mocking")]
        slangs_col.controls = _chunk_rows(s_pills, 2)

        custom_holder.content = ft.Container(content=ft.Text(tr(lang, "pre_custom"), size=int(12 * mult), weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE), padding=ft.Padding.symmetric(horizontal=12, vertical=8), border_radius=9, alignment=ft.Alignment.CENTER, bgcolor="#9333EA" if cpk == "custom" else "#B45309", border=ft.Border.all(2 if cpk == "custom" else 1, ft.Colors.AMBER_300), ink=True, on_click=lambda _: _pick_slang("custom"))
        font_row.controls = [make_pill(f"{p}%", p == cp, ft.Colors.GREEN_700, ft.Colors.BLUE_GREY_100, ft.Colors.GREY_900, ft.Colors.GREEN_400 if p == cp else ft.Colors.BLUE_GREY_400, mult, lambda _, v=p: (CW_STATE.update({"font_pct": v}), _refresh_all(), page.update()), True) for p in (0, 25, 50, 75, 100)]
        themes_row.controls = [make_theme_swatch(k, v, k == ct, lambda tk: (CW_STATE.update({"theme_key": tk}), _refresh_all(), page.update())) for k, v in THEMES_GALLERY.items()]

    def _pick_slang(pk: str):
        CW_STATE.update({"preset_key": pk, "slang_key": PRESETS_CONFIG.get(pk, PRESETS_CONFIG["mocking"])["slang"]})
        wizard_holder.visible = (pk == "custom")
        _refresh_all()
        page.update()

    wizard_holder.content = build_custom_slang_wizard(page, lang, mult, lambda: _pick_slang("mocking"))
    _refresh_all()

    tts_row = ft.Row([ft.Text(f"🗣️ {tr(lang, 'set_tts')}", size=int(12 * mult), expand=True), ft.Switch(value=CW_STATE.get("tts_on", False), on_change=lambda e: CW_STATE.update({"tts_on": e.control.value}))])
    sound_row = ft.Row([ft.Text(f"🔊 {tr(lang, 'set_sound')}", size=int(12 * mult), expand=True), ft.Switch(value=CW_STATE.get("voice_on", False), on_change=lambda e: CW_STATE.update({"voice_on": e.control.value}))])
    save_btn = ft.Container(content=ft.Text(f"✓ {tr(lang, 'done')}", size=int(12 * mult), weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE), padding=ft.Padding.symmetric(horizontal=11, vertical=6), border_radius=8, bgcolor=ft.Colors.GREEN_700, ink=True, on_click=lambda _: (page.pop_dialog(), on_apply()))
    title_bar = ft.Row([ft.Text(tr(lang, "set_title"), size=int(15 * mult), weight=ft.FontWeight.BOLD), save_btn], alignment=ft.MainAxisAlignment.SPACE_BETWEEN)

    body = ft.Column([
        ft.Text(tr(lang, "set_mode"), size=int(12 * mult), weight=ft.FontWeight.BOLD), modes_col,
        ft.Text(tr(lang, "set_topics"), size=int(12 * mult), weight=ft.FontWeight.BOLD), topics_col,
        ft.Text(tr(lang, "set_slang"), size=int(12 * mult), weight=ft.FontWeight.BOLD), slangs_col, custom_holder, wizard_holder,
        build_settings_footer(page, lang, mult, on_open_mail, session), ft.Divider(height=1),
        ft.Text(tr(lang, "set_font"), size=int(12 * mult), weight=ft.FontWeight.BOLD), font_row,
        ft.Text(tr(lang, "set_theme"), size=int(12 * mult), weight=ft.FontWeight.BOLD), themes_row,
        tts_row, sound_row,
    ], tight=not is_mob, spacing=6, scroll=ft.ScrollMode.AUTO, expand=is_mob)

    dlg = ft.AlertDialog(modal=is_mob, on_dismiss=lambda _: on_apply(), inset_padding=ft.Padding.all(10) if is_mob else ft.Padding.symmetric(horizontal=40, vertical=20), title=title_bar, content=ft.Container(width=w, height=(page.height - 110) if (is_mob and page.height) else None, content=body))
    page.show_dialog(dlg)
