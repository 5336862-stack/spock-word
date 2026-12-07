"""
Модуль: ui_crossword/ad_banner.py
Назначение: Витрина Оазис в нижней части экрана с тонкой нейтральной рамкой, арт-превью и выкупом за 3 МФО.
"""
import time
import flet as ft
from ui_crossword.state import CW_STATE, THEMES_GALLERY
from ui_crossword.i18n_cw import tr
from ui_crossword.widgets_cw import open_ext_url

HOUSE_ADS = [
    {"tag_key": "oasis", "text_key": "promo_mb", "url": "https://coperpetuum.ru", "is_external": False, "art": ("🎵", "#7E22CE", "#312E81")},
    {"tag_key": "oasis_pack", "text_key": "promo_lang", "url": "https://coperp.ru", "is_external": False, "art": ("🌍", "#0F766E", "#164E63")},
    {"tag_key": "ad_partner", "text_key": "promo_partner", "url": "https://coperpetuum.ru", "is_external": True, "art": ("✨", "#B45309", "#7C2D12")},
]

def _abstract_art(emoji: str, c1: str, c2: str) -> ft.Container:
    return ft.Container(
        width=50, height=44, border_radius=9,
        gradient=ft.LinearGradient(begin=ft.Alignment.TOP_LEFT, end=ft.Alignment.BOTTOM_RIGHT, colors=[c1, c2]),
        content=ft.Stack([
            ft.Container(width=24, height=24, border_radius=12, bgcolor=ft.Colors.with_opacity(0.24, ft.Colors.WHITE), left=-4, top=-4),
            ft.Container(width=16, height=16, border_radius=8, bgcolor=ft.Colors.with_opacity(0.22, ft.Colors.AMBER_200), right=2, bottom=2),
            ft.Container(content=ft.Text(emoji, size=18), alignment=ft.Alignment.CENTER),
        ]),
    )

def _promo_card(page: ft.Page, lang: str, t_cfg: dict, ad: dict, idx: int, on_spend_mfo) -> ft.Container:
    uid = CW_STATE.get("user_id", "u_local")
    base_url = ad.get("url", "https://coperpetuum.ru")
    sep = "&" if "?" in base_url else "?"
    target_url = f"{base_url}{sep}uid={uid}"

    tag_txt = ad.get("tag") or tr(lang, ad.get("tag_key", "oasis"))
    body_txt = ad.get("text") or tr(lang, ad.get("text_key", "promo_mb"))
    art = ad.get("art") or (("✨", "#0F766E", "#1E1B4B") if idx % 2 else ("🎵", "#7E22CE", "#1E1B4B"))
    thin_brd = ft.Colors.with_opacity(0.45, ft.Colors.WHITE) if t_cfg["mode"] == ft.ThemeMode.DARK else t_cfg["ad_brd"]

    badge = ft.Container(
        content=ft.Text(tag_txt, size=9, weight=ft.FontWeight.W_600, color=t_cfg["muted_fg"]),
        padding=ft.Padding.symmetric(horizontal=5, vertical=1),
        border=ft.Border.all(0.6, thin_brd),
        border_radius=4,
    )

    can_mute = CW_STATE.get("balance_mfo", 0.0) >= 3.0
    mute_btn = ft.Container(
        content=ft.Text("✕ -3💰", size=9, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE if can_mute else t_cfg["muted_fg"]),
        padding=ft.Padding.symmetric(horizontal=6, vertical=2),
        border_radius=4, bgcolor=ft.Colors.AMBER_800 if can_mute else t_cfg["card_bg"],
        border=ft.Border.all(0.6, thin_brd),
        tooltip=tr(lang, "ad_mute_tip"), ink=can_mute,
        on_click=(lambda _: on_spend_mfo(3.0)) if can_mute else None,
    )

    left_col = ft.Column([
        ft.Row([badge, mute_btn] if idx == 0 else [badge], spacing=6),
        ft.Text(body_txt, size=11, color=t_cfg["ad_fg"], max_lines=2),
    ], spacing=3, expand=True)

    return ft.Container(
        content=ft.Row([left_col, _abstract_art(*art)], spacing=8, vertical_alignment=ft.CrossAxisAlignment.CENTER),
        padding=8, bgcolor=t_cfg["ad_bg"], border_radius=9,
        border=ft.Border.all(0.6, thin_brd), ink=True,
        on_click=lambda _: open_ext_url(page, target_url),
    )

def build_ad_banner(page: ft.Page, lang: str, on_spend_mfo) -> ft.Control:
    if time.time() < CW_STATE.get("ad_muted_until", 0):
        return ft.Container(height=0, visible=False)

    t_cfg = THEMES_GALLERY.get(CW_STATE["theme_key"], THEMES_GALLERY["bright_color"])
    remote_ads = CW_STATE.get("remote_ads")
    pool = remote_ads if isinstance(remote_ads, list) and len(remote_ads) >= 2 else HOUSE_ADS
    shift = int(time.time() // 25) % len(pool)

    return ft.Column([
        _promo_card(page, lang, t_cfg, pool[shift], 0, on_spend_mfo),
        _promo_card(page, lang, t_cfg, pool[(shift + 1) % len(pool)], 1, on_spend_mfo),
    ], spacing=6)
