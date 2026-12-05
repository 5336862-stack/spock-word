"""
Модуль: ui_crossword/view_game.py
Назначение: Сборка главного экрана «Спок-ворд» (адаптивная шапка, игровое поле и подвал Оазис).
"""
import webbrowser
import flet as ft
from ui_crossword.state import CW_STATE, THEMES_GALLERY, AUTHOR_CONTACTS
from ui_crossword.i18n_cw import tr
from ui_crossword.widgets_cw import build_flag_icon
from ui_crossword.board_modes import build_round_finished, build_active_board


def _compact_icon(icon_name, color, tip: str, on_click) -> ft.Container:
    return ft.Container(
        content=ft.Icon(icon_name, size=17, color=color),
        padding=5,
        border_radius=8,
        tooltip=tip,
        ink=True,
        on_click=on_click,
    )


def build_crossword_screen(session, on_swipe, on_save_cells, on_restart, on_cycle_lang, on_toggle_sound, on_open_settings, on_open_lk, on_open_mail) -> ft.Column:
    t_cfg = THEMES_GALLERY.get(CW_STATE["theme_key"], THEMES_GALLERY["color"])
    scale = CW_STATE["font_scale"]
    lang = CW_STATE["lang"]
    is_mob = CW_STATE["is_mobile"]
    is_inv = CW_STATE.get("inverted_mode", False)
    sound_on = CW_STATE.get("voice_on", True)

    def toggle_inverted(_):
        CW_STATE["inverted_mode"] = not is_inv
        on_restart()

    mfo_badge = ft.Container(
        content=ft.Text(f"💰{CW_STATE['balance_mfo']}", size=11, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE),
        bgcolor=ft.Colors.AMBER_900, padding=ft.Padding.symmetric(horizontal=6, vertical=4), border_radius=8, ink=True, on_click=lambda _: on_open_lk(),
    )
    inv_label = "🔄" if is_mob else f"🔄 {tr(lang, 'inverted')}"
    inv_chip = ft.Container(
        content=ft.Text(inv_label, size=10, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE if is_inv else ft.Colors.GREY_300),
        bgcolor=ft.Colors.PURPLE_700 if is_inv else ft.Colors.SURFACE_CONTAINER_HIGH,
        padding=ft.Padding.symmetric(horizontal=6, vertical=4), border_radius=8,
        border=ft.Border.all(1, t_cfg["accent"] if is_inv else ft.Colors.OUTLINE_VARIANT),
        tooltip=tr(lang, "inverted"), ink=True, on_click=toggle_inverted,
    )
    sound_btn = _compact_icon(
        ft.Icons.VOLUME_UP if sound_on else ft.Icons.VOLUME_OFF,
        t_cfg["accent"] if sound_on else ft.Colors.GREY_500,
        tr(lang, "mute_tip"),
        lambda _: on_toggle_sound(),
    )
    lang_btn = ft.Container(
        content=build_flag_icon(lang), padding=ft.Padding.symmetric(horizontal=5, vertical=5),
        border_radius=8, border=ft.Border.all(1, ft.Colors.OUTLINE_VARIANT), ink=True, on_click=lambda _: on_cycle_lang(),
    )
    set_btn = _compact_icon(ft.Icons.SETTINGS, ft.Colors.GREY_300, tr(lang, "set_title"), lambda _: on_open_settings())

    title_size = 13 if is_mob else int(16 * scale)
    header = ft.Row([
        ft.Text(f"🧩 {tr(lang, 'title')}", size=title_size, weight=ft.FontWeight.BOLD),
        ft.Row([mfo_badge, inv_chip, sound_btn, lang_btn, set_btn], spacing=3),
    ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN)

    center_block = (
        build_round_finished(session, t_cfg, lang, on_restart)
        if session.is_finished
        else build_active_board(session, t_cfg, lang, on_swipe, on_save_cells)
    )

    socials = [ft.Container(content=ft.Text(c, size=10, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE), padding=ft.Padding.symmetric(horizontal=6, vertical=4), bgcolor=ft.Colors.INDIGO_700, border_radius=6, ink=True, on_click=lambda _, u=u: webbrowser.open(u)) for c, u in [("MAX", AUTHOR_CONTACTS["max"]), ("TG", AUTHOR_CONTACTS["tg"]), ("WA", AUTHOR_CONTACTS["wa"]), ("ОК", AUTHOR_CONTACTS["ok"])]]
    comm_row = ft.Row([ft.OutlinedButton(content=ft.Row([ft.Icon(ft.Icons.MAIL_OUTLINE, size=13), ft.Text(tr(lang, "author"), size=11)], spacing=4), on_click=lambda _: on_open_mail()), ft.Row(socials, spacing=3)], alignment=ft.MainAxisAlignment.SPACE_BETWEEN)
    promo_slot = ft.Container(content=ft.Row([ft.Container(content=ft.Text(tr(lang, "oasis"), size=9, weight=ft.FontWeight.BOLD, color=ft.Colors.AMBER_300), padding=ft.Padding.symmetric(horizontal=5, vertical=2), border=ft.Border.all(1, ft.Colors.AMBER_400), border_radius=4), ft.Text(tr(lang, "promo"), size=11, color=ft.Colors.GREY_300, expand=True)], spacing=6), padding=8, bgcolor=ft.Colors.SURFACE_CONTAINER_LOW, border_radius=8, ink=True, on_click=lambda _: webbrowser.open("https://musicbox-lab.ru"))

    return ft.Column([header, ft.Divider(height=1), center_block, ft.Divider(height=1), comm_row, promo_slot], spacing=8, scroll=ft.ScrollMode.AUTO, horizontal_alignment=ft.CrossAxisAlignment.STRETCH)
