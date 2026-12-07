"""
Модуль: ui_crossword/view_game.py
Назначение: Сборка главного экрана «Спок-ворд» (ровная шапка 38px под палец, 3 режима и витрина Оазис).
"""
import flet as ft
from ui_crossword.state import CW_STATE, THEMES_GALLERY
from ui_crossword.i18n_cw import tr
from ui_crossword.widgets_cw import build_flag_icon
from ui_crossword.board_modes import build_round_finished, build_active_board
from ui_crossword.ortho_board import build_ortho_board
from ui_crossword.ad_banner import build_ad_banner

MODE_ICONS = {"classic": "🧩", "inverted": "🔄", "ortho": "✍️"}
HDR_H = 38


def build_crossword_screen(page: ft.Page, session, on_swipe, on_ortho_toggle, on_ortho_submit, on_spend_mfo, on_restart, on_cycle_lang, on_open_settings, on_open_lk) -> ft.Column:
    t_cfg = THEMES_GALLERY.get(CW_STATE["theme_key"], THEMES_GALLERY["bright_color"])
    lang = CW_STATE["lang"]
    is_mob = CW_STATE["is_mobile"]
    g_mode = CW_STATE.get("game_mode", "classic")

    def cycle_mode(_):
        order = ["classic", "inverted", "ortho"]
        CW_STATE["game_mode"] = order[(order.index(g_mode) + 1) % len(order)]
        on_restart()

    mfo_badge = ft.Container(
        content=ft.Text(f"💰{CW_STATE['balance_mfo']}", size=12, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE),
        height=HDR_H, alignment=ft.Alignment.CENTER,
        bgcolor=ft.Colors.AMBER_900, padding=ft.Padding.symmetric(horizontal=9, vertical=0), border_radius=10, ink=True, on_click=lambda _: on_open_lk(),
    )
    m_icon = MODE_ICONS.get(g_mode, "🧩")
    m_title = tr(lang, f"mode_{g_mode}")
    mode_chip = ft.Container(
        content=ft.Text(f"{m_icon} {m_title}" if not is_mob else f"{m_icon} {m_title[:4]}.", size=11, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE),
        height=HDR_H, alignment=ft.Alignment.CENTER,
        bgcolor=ft.Colors.PURPLE_700 if g_mode != "classic" else ft.Colors.BLUE_GREY_700,
        padding=ft.Padding.symmetric(horizontal=9, vertical=0), border_radius=10,
        border=ft.Border.all(1, t_cfg["accent"] if g_mode != "classic" else ft.Colors.OUTLINE_VARIANT),
        tooltip=m_title, ink=True, on_click=cycle_mode,
    )
    lang_btn = ft.Container(
        content=build_flag_icon(lang), height=HDR_H, alignment=ft.Alignment.CENTER,
        padding=ft.Padding.symmetric(horizontal=8, vertical=0), border_radius=10,
        bgcolor=ft.Colors.SURFACE_CONTAINER_HIGH,
        border=ft.Border.all(1, ft.Colors.OUTLINE_VARIANT), ink=True, on_click=lambda _: on_cycle_lang(),
    )
    set_btn = ft.Container(
        content=ft.Icon(ft.Icons.SETTINGS, size=20),
        width=HDR_H, height=HDR_H, alignment=ft.Alignment.CENTER,
        border_radius=10, bgcolor=ft.Colors.SURFACE_CONTAINER_HIGH,
        border=ft.Border.all(1, ft.Colors.OUTLINE_VARIANT),
        tooltip=tr(lang, "set_title"), ink=True, on_click=lambda _: on_open_settings(),
    )

    header = ft.Row([
        ft.Text(f"🧩 {tr(lang, 'title')}", size=13 if is_mob else 16, weight=ft.FontWeight.BOLD),
        ft.Row([mfo_badge, mode_chip, lang_btn, set_btn], spacing=4),
    ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN, vertical_alignment=ft.CrossAxisAlignment.CENTER)

    if g_mode == "ortho":
        center_block = build_ortho_board(session, t_cfg, lang, on_ortho_toggle, on_ortho_submit, on_restart)
    elif session.is_finished:
        center_block = build_round_finished(session, t_cfg, lang, on_restart)
    else:
        center_block = build_active_board(page, session, t_cfg, lang, on_swipe)

    ad_slot = build_ad_banner(page, lang, on_spend_mfo)
    return ft.Column([header, ft.Divider(height=1), center_block, ft.Divider(height=1), ad_slot], spacing=8, scroll=ft.ScrollMode.AUTO, horizontal_alignment=ft.CrossAxisAlignment.STRETCH)
