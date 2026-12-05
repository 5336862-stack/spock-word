"""
Модуль: ui_crossword/widgets_cw.py
Назначение: Базовые UI-компоненты Спок-Ворда (векторные бейджи-стрелки, свайп-кнопки, флаг языка).
"""
import flet as ft


def arrow_badge(icon_name, is_blue_box: bool) -> ft.Container:
    return ft.Container(
        content=ft.Icon(icon_name, size=14, color=ft.Colors.WHITE if is_blue_box else ft.Colors.BLUE_800),
        width=20, height=20,
        bgcolor=ft.Colors.BLUE_700 if is_blue_box else ft.Colors.WHITE,
        border_radius=5,
        border=ft.Border.all(1, ft.Colors.BLUE_300 if is_blue_box else ft.Colors.BLUE_700),
        alignment=ft.Alignment.CENTER,
    )


def swipe_btn(label: str, icon_name, is_blue_box: bool, bg_color, on_click) -> ft.Container:
    return ft.Container(
        content=ft.Row(
            [arrow_badge(icon_name, is_blue_box), ft.Text(label, size=12, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE)],
            alignment=ft.MainAxisAlignment.CENTER,
            spacing=6,
        ),
        height=38, bgcolor=bg_color, border_radius=19, expand=True, ink=True, on_click=on_click,
        border=ft.Border.all(1, ft.Colors.OUTLINE_VARIANT),
    )


def build_flag_icon(lang_code: str) -> ft.Container:
    code = lang_code.upper()
    if code == "EN":
        stripes = [ft.Container(bgcolor=ft.Colors.RED_700 if i % 2 == 0 else ft.Colors.WHITE, expand=True) for i in range(5)]
        body = ft.Stack([
            ft.Column(stripes, spacing=0),
            ft.Container(content=ft.Text("★", size=7, color=ft.Colors.WHITE), width=11, height=9, bgcolor=ft.Colors.INDIGO_900),
        ])
    elif code == "IT":
        body = ft.Row([ft.Container(bgcolor=c, expand=True) for c in (ft.Colors.GREEN_700, ft.Colors.WHITE, ft.Colors.RED_700)], spacing=0)
    else:
        body = ft.Column([ft.Container(bgcolor=c, expand=True) for c in (ft.Colors.WHITE, ft.Colors.BLUE_700, ft.Colors.RED_700)], spacing=0)
    return ft.Container(
        content=body, width=22, height=15, border_radius=3,
        clip_behavior=ft.ClipBehavior.ANTI_ALIAS, border=ft.Border.all(1, ft.Colors.GREY_500),
    )
