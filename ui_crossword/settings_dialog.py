"""
Модуль: ui_crossword/settings_dialog.py
Назначение: Диалог Настроек с мгновенным переключением языка, цветными заголовками-отбивками и мастером сленга.
"""
import flet as ft
from ui_crossword.state import CW_STATE, THEMES_GALLERY, PRESETS_CONFIG
from ui_crossword.i18n_cw import tr
from ui_crossword.board_modes import _font_mult
from ui_crossword.slang_vote import build_custom_slang_wizard
from ui_crossword.settings_parts import make_pill, make_theme_swatch, build_settings_footer
from ui_crossword.lang_picker import build_lang_picker_block
from crossword_engine.spont_repo import get_available_topics

def _sec_hdr(lbl_ctrl: ft.Text, color_hex: str) -> ft.Row:
    lbl_ctrl.color = color_hex
    return ft.Row([
        lbl_ctrl,
        ft.Container(height=1.5, bgcolor=ft.Colors.with_opacity(0.45, color_hex), expand=True, border_radius=1),
    ], spacing=8, vertical_alignment=ft.CrossAxisAlignment.CENTER)

def open_settings_matryoshka(page: ft.Page, on_apply, on_open_mail, session=None):
    is_mob, mult = CW_STATE["is_mobile"], _font_mult()
    w = min(page.width - 32, 345) if (is_mob and page.width) else (345 if is_mob else 430)
    sel_topics = set(CW_STATE.get("selected_topics", []))

    title_txt = ft.Text("", size=int(15 * mult), weight=ft.FontWeight.BOLD)
    save_txt = ft.Text("", size=int(13 * mult), weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE)
    lbl_mode = ft.Text("", size=int(12 * mult), weight=ft.FontWeight.BOLD)
    lbl_topics = ft.Text("", size=int(12 * mult), weight=ft.FontWeight.BOLD)
    lbl_slang = ft.Text("", size=int(12 * mult), weight=ft.FontWeight.BOLD)
    lbl_font = ft.Text("", size=int(12 * mult), weight=ft.FontWeight.BOLD)
    lbl_theme = ft.Text("", size=int(12 * mult), weight=ft.FontWeight.BOLD)
    lbl_tts = ft.Text("", size=int(12 * mult), weight=ft.FontWeight.W_600, expand=True)
    lbl_sound = ft.Text("", size=int(12 * mult), weight=ft.FontWeight.W_600, expand=True)

    modes_col, topics_col, slangs_col = ft.Column(spacing=5), ft.Column(spacing=5), ft.Column(spacing=5)
    custom_holder, footer_holder, lang_holder = ft.Container(), ft.Container(), ft.Container()
    wizard_holder = ft.Container(visible=(CW_STATE["preset_key"] == "custom"))
    font_row, themes_row = ft.Row(spacing=4), ft.Row(spacing=6, alignment=ft.MainAxisAlignment.SPACE_BETWEEN)

    def _chunk_rows(pills: list[ft.Control], per_row: int) -> list[ft.Row]:
        return [ft.Row(pills[i:i + per_row], spacing=5) for i in range(0, len(pills), per_row)]

    def _refresh_all():
        lng = CW_STATE["lang"]
        cm, cp, ct, cpk = CW_STATE.get("game_mode", "classic"), int(CW_STATE.get("font_pct", 50)), CW_STATE.get("theme_key", "bright_color"), CW_STATE["preset_key"]
        topics_dict = get_available_topics(lng)

        title_txt.value, save_txt.value = tr(lng, "set_title"), f"✓ {tr(lng, 'done')}"
        lbl_mode.value, lbl_topics.value, lbl_slang.value = tr(lng, "set_mode"), tr(lng, "set_topics"), tr(lng, "set_slang")
        lbl_font.value, lbl_theme.value = tr(lng, "set_font"), tr(lng, "set_theme")
        lbl_tts.value, lbl_sound.value = f"🗣️ {tr(lng, 'set_tts')}", f"🔊 {tr(lng, 'set_sound')}"

        m_pills = [make_pill(f"{ico} {tr(lng, f'mode_{m}')}", m == cm, ft.Colors.PURPLE_700, ft.Colors.PURPLE_100, ft.Colors.PURPLE_900, ft.Colors.PURPLE_400, mult, lambda _, x=m: (CW_STATE.update({"game_mode": x}), _refresh_all(), page.update()), True) for m, ico in (("classic", "🧩"), ("inverted", "🔄"), ("ortho", "✍️"))]
        modes_col.controls = _chunk_rows(m_pills, 2)

        t_pills = [make_pill(f"{'✓ ' if k in sel_topics else ''}{lbl}", k in sel_topics, ft.Colors.INDIGO_700, ft.Colors.INDIGO_100, ft.Colors.INDIGO_900, ft.Colors.INDIGO_400, mult, lambda _, x=k: (sel_topics.remove(x) if x in sel_topics else sel_topics.add(x), CW_STATE.update({"selected_topics": list(sel_topics)}), _refresh_all(), page.update()), True) for k, lbl in topics_dict.items()]
        topics_col.controls = _chunk_rows(t_pills, 3)

        s_pills = [make_pill(tr(lng, f"pre_{k}"), k == cpk, ft.Colors.TEAL_700, ft.Colors.TEAL_100, ft.Colors.TEAL_900, ft.Colors.TEAL_400, mult, lambda _, x=k: _pick_slang(x), True) for k in ("youth", "business", "romantic", "mocking")]
        slangs_col.controls = _chunk_rows(s_pills, 2)

        custom_holder.content = ft.Container(content=ft.Text(tr(lng, "pre_custom"), size=int(12 * mult), weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE), padding=ft.Padding.symmetric(horizontal=12, vertical=8), border_radius=9, alignment=ft.Alignment.CENTER, bgcolor="#9333EA" if cpk == "custom" else "#B45309", border=ft.Border.all(2 if cpk == "custom" else 1, ft.Colors.AMBER_300), ink=True, on_click=lambda _: _pick_slang("custom"))
        font_row.controls = [make_pill(f"{p}%", p == cp, ft.Colors.GREEN_700, ft.Colors.BLUE_GREY_100, ft.Colors.GREY_900, ft.Colors.GREEN_400 if p == cp else ft.Colors.BLUE_GREY_400, mult, lambda _, v=p: (CW_STATE.update({"font_pct": v}), _refresh_all(), page.update()), True) for p in (0, 25, 50, 75, 100)]
        themes_row.controls = [make_theme_swatch(k, v, k == ct, lambda tk: (CW_STATE.update({"theme_key": tk}), _refresh_all(), page.update())) for k, v in THEMES_GALLERY.items()]
        footer_holder.content = build_settings_footer(page, lng, mult, on_open_mail, session)
        wizard_holder.content = build_custom_slang_wizard(page, lng, mult, lambda: _pick_slang("mocking"))

    def _pick_slang(pk: str):
        CW_STATE.update({"preset_key": pk, "slang_key": PRESETS_CONFIG.get(pk, PRESETS_CONFIG["mocking"])["slang"]})
        wizard_holder.visible = (pk == "custom")
        _refresh_all()
        page.update()

    def _on_lang_live():
        lang_holder.content = build_lang_picker_block(page, CW_STATE["lang"], mult, _on_lang_live)
        _refresh_all()

    lang_holder.content = build_lang_picker_block(page, CW_STATE["lang"], mult, _on_lang_live)
    _refresh_all()

    tts_row = ft.Row([lbl_tts, ft.Switch(value=CW_STATE.get("tts_on", False), on_change=lambda e: CW_STATE.update({"tts_on": e.control.value}))])
    sound_row = ft.Row([lbl_sound, ft.Switch(value=CW_STATE.get("voice_on", False), on_change=lambda e: CW_STATE.update({"voice_on": e.control.value}))])
    save_btn = ft.Container(content=save_txt, padding=ft.Padding.symmetric(horizontal=18, vertical=8), border_radius=8, bgcolor=ft.Colors.GREEN_700, ink=True, on_click=lambda _: (page.pop_dialog(), on_apply()))
    title_bar = ft.Row([title_txt, save_btn], alignment=ft.MainAxisAlignment.SPACE_BETWEEN)

    body = ft.Column([
        _sec_hdr(lbl_mode, "#7E22CE"), modes_col,
        _sec_hdr(lbl_topics, "#3730A3"), topics_col,
        lang_holder,
        _sec_hdr(lbl_slang, "#0F766E"), slangs_col, custom_holder, wizard_holder,
        footer_holder,
        _sec_hdr(lbl_font, "#15803D"), font_row,
        _sec_hdr(lbl_theme, "#C2410C"), themes_row,
        tts_row, sound_row,
    ], tight=not is_mob, spacing=6, scroll=ft.ScrollMode.AUTO, expand=is_mob)

    dlg = ft.AlertDialog(
        modal=is_mob, on_dismiss=lambda _: on_apply(),
        inset_padding=ft.Padding.all(6) if is_mob else ft.Padding.symmetric(horizontal=40, vertical=20),
        title_padding=ft.Padding.only(left=14, right=14, top=12, bottom=4),
        content_padding=ft.Padding.symmetric(horizontal=14, vertical=8),
        title=title_bar,
        content=ft.Container(width=w, height=(page.height - 96) if (is_mob and page.height) else None, content=body),
    )
    page.show_dialog(dlg)
