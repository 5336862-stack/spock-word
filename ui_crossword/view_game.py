"""
Модуль: ui_crossword/view_game.py
Назначение: Сборка главного экрана «Спок-ворд» (шапка с кнопкой «Наизнанку», центр и подвал Оазис).
"""
import webbrowser
import flet as ft
from ui_crossword.state import CW_STATE, THEMES_GALLERY, AUTHOR_CONTACTS
from ui_crossword.i18n_cw import tr
from ui_crossword.widgets_cw import build_flag_icon
from ui_crossword.board_modes import build_round_finished, build_active_board


def build_crossword_screen(session, on_swipe, on_save_cells, on_restart, on_cycle_lang, on_open_settings, on_open_lk, on_open_mail) -> ft.Column:
    t_cfg = THEMES_GALLERY.get(CW_STATE["theme_key"], THEMES_GALLERY["color"])
    scale = CW_STATE["font_scale"]
    lang = CW_STATE["lang"]
    is_inv = CW_STATE.get("inverted_mode", False)

    def toggle_inverted(_):
        CW_STATE["inverted_mode"] = not is_inv
        on_restart()

    mfo_badge = ft.Container(
        content=ft.Text(f"💰{CW_STATE['balance_mfo']}", size=11, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE),
        bgcolor=ft.Colors.AMBER_900, padding=ft.Padding.symmetric(horizontal=7, vertical=5), border_radius=8, ink=True, on_click=lambda _: on_open_lk(),
    )
    inv_chip = ft.Container(
        content=ft.Text(f"🔄 {tr(lang, 'inverted')}", size=10, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE if is_inv else ft.Colors.GREY_300),
        bgcolor=ft.Colors.PURPLE_700 if is_inv else ft.Colors.SURFACE_CONTAINER_HIGH,
        padding=ft.Padding.symmetric(horizontal=7, vertical=5), border_radius=8,
        border=ft.Border.all(1, t_cfg["accent"] if is_inv else ft.Colors.OUTLINE_VARIANT),
        ink=True, on_click=toggle_inverted,
    )
    lang_btn = ft.Container(
        content=build_flag_icon(lang), padding=ft.Padding.symmetric(horizontal=6, vertical=5),
        border_radius=8, border=ft.Border.all(1, ft.Colors.OUTLINE_VARIANT), ink=True, on_click=lambda _: on_cycle_lang(),
    )
    header = ft.Row([
        ft.Text(f"🧩 {tr(lang, 'title')}", size=int(16 * scale), weight=ft.FontWeight.BOLD),
        ft.Row([mfo_badge, inv_chip, lang_btn, ft.IconButton(icon=ft.Icons.SETTINGS, icon_size=18, padding=2, on_click=lambda _: on_open_settings())], spacing=3),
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
