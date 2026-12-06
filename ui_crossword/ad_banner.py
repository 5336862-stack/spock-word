"""
Модуль: ui_crossword/ad_banner.py
Назначение: Управляемый рекламный и кросс-промо слот семейства Оазис (ротация, Deep Link и выкуп за МФО).
"""
import time
import webbrowser
import flet as ft
from ui_crossword.state import CW_STATE
from ui_crossword.i18n_cw import tr

HOUSE_ADS = [
    {
        "tag_key": "oasis",
        "text_key": "promo_mb",
        "url": "https://coperpetuum.ru",
        "is_external": False,
    },
    {
        "tag_key": "oasis_pack",
        "text_key": "promo_lang",
        "url": "https://coperpetuum.ru",
        "is_external": False,
    },
    {
        "tag_key": "ad_partner",
        "text_key": "promo_partner",
        "url": "https://coperpetuum.ru",
        "is_external": True,
    },
]

def _pick_active_ad() -> dict:
    remote_ads = CW_STATE.get("remote_ads")
    pool = remote_ads if isinstance(remote_ads, list) and remote_ads else HOUSE_ADS
    idx = int(time.time() // 25) % len(pool)
    return pool[idx]

def build_ad_banner(lang: str, on_spend_mfo) -> ft.Container:
    if time.time() < CW_STATE.get("ad_muted_until", 0):
        return ft.Container(height=0, visible=False)

    ad = _pick_active_ad()
    uid = CW_STATE.get("user_id", "u_local")
    base_url = ad.get("url", "https://coperpetuum.ru")
    sep = "&" if "?" in base_url else "?"
    target_url = f"{base_url}{sep}uid={uid}"

    tag_txt = ad.get("tag") or tr(lang, ad.get("tag_key", "oasis"))
    body_txt = ad.get("text") or tr(lang, ad.get("text_key", "promo_mb"))
    is_ext = bool(ad.get("is_external", False))

    badge = ft.Container(
        content=ft.Text(tag_txt, size=9, weight=ft.FontWeight.BOLD, color=ft.Colors.CYAN_200 if is_ext else ft.Colors.AMBER_300),
        padding=ft.Padding.symmetric(horizontal=5, vertical=2),
        border=ft.Border.all(1, ft.Colors.CYAN_400 if is_ext else ft.Colors.AMBER_400),
        border_radius=4,
    )

    can_mute = CW_STATE.get("balance_mfo", 0.0) >= 3.0
    mute_btn = ft.Container(
        content=ft.Text("✕ -3💰", size=9, weight=ft.FontWeight.BOLD, color=ft.Colors.AMBER_200 if can_mute else ft.Colors.GREY_600),
        padding=ft.Padding.symmetric(horizontal=5, vertical=2),
        border_radius=4,
        bgcolor=ft.Colors.SURFACE_CONTAINER_HIGH,
        tooltip=tr(lang, "ad_mute_tip"),
        ink=can_mute,
        on_click=(lambda _: on_spend_mfo(3.0)) if can_mute else None,
    )

    return ft.Container(
        content=ft.Row([
            badge,
            ft.Text(body_txt, size=11, color=ft.Colors.GREY_300, expand=True, max_lines=2),
            mute_btn,
        ], spacing=6, vertical_alignment=ft.CrossAxisAlignment.CENTER),
        padding=8,
        bgcolor=ft.Colors.SURFACE_CONTAINER_LOW,
        border_radius=8,
        border=ft.Border.all(1, ft.Colors.OUTLINE_VARIANT),
        ink=True,
        on_click=lambda _: webbrowser.open(target_url),
    )
