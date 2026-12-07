"""
Модуль: ui_crossword/ortho_board.py
Назначение: Отрисовка игрового поля и результатов режима «Спок-опрос» (Орфография).
"""
import time
import flet as ft
from ui_crossword.state import CW_STATE
from ui_crossword.i18n_cw import tr
from ui_crossword.board_modes import _font_mult


def build_ortho_board(session, t_cfg: dict, lang: str, on_toggle_idx, on_submit, on_restart) -> ft.Column:
    scale = _font_mult()
    is_mob = CW_STATE["is_mobile"]
    elapsed = round(time.time() - session.start_time, 1)
    timer_str = f" • ⏱️{elapsed}s" if CW_STATE["show_timer"] else ""

    meta_line = ft.Row([
        ft.Text(
            f"{tr(lang, 'ortho_picked', cur=len(session.selected), req=session.target_count)}{timer_str}",
            size=11 if is_mob else 12,
            weight=ft.FontWeight.BOLD,
            color=t_cfg["accent"],
        ),
        ft.Text(tr(lang, "ortho_task", req=session.target_count), size=10 if is_mob else 11, color=ft.Colors.GREY_400),
    ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN)

    rows = []
    opts = session.options
    for r in range(0, len(opts), 2):
        pair_widgets = []
        for opt in opts[r:r + 2]:
            idx = opt["idx"]
            is_sel = idx in session.selected
            bg = ft.Colors.SURFACE_CONTAINER_HIGH
            brd = ft.Colors.OUTLINE_VARIANT
            badge = "☑️" if is_sel else "⬜"

            if session.is_finished:
                if is_sel and opt["is_correct"]:
                    bg, brd, badge = ft.Colors.GREEN_900, ft.Colors.GREEN_400, "✅"
                elif is_sel and not opt["is_correct"]:
                    bg, brd, badge = ft.Colors.RED_900, ft.Colors.RED_400, "❌"
                elif not is_sel and opt["is_correct"]:
                    bg, brd, badge = ft.Colors.INDIGO_900, ft.Colors.CYAN_300, "💡"
                else:
                    badge = "➖"
            elif is_sel:
                bg = ft.Colors.INDIGO_700
                brd = t_cfg["accent"]

            sub = f"→ {opt['correct_word']}" if (session.is_finished and not opt["is_correct"]) else opt["hint"]
            tile = ft.Container(
                content=ft.Column([
                    ft.Row([
                        ft.Text(badge, size=12),
                        ft.Text(opt["text"], size=int((12 if is_mob else 14) * scale), weight=ft.FontWeight.BOLD, expand=True),
                    ], spacing=4),
                    ft.Text(sub, size=9 if is_mob else 10, color=ft.Colors.GREY_300),
                ], spacing=2),
                padding=ft.Padding.symmetric(horizontal=8, vertical=6),
                bgcolor=bg,
                border_radius=8,
                border=ft.Border.all(1.5 if is_sel else 1, brd),
                expand=True,
                ink=not session.is_finished,
                on_click=(lambda _, i=idx: on_toggle_idx(i)) if not session.is_finished else None,
            )
            pair_widgets.append(tile)
        rows.append(ft.Row(pair_widgets, spacing=6))

    grid = ft.Column(rows, spacing=6)

    if not session.is_finished:
        action_btn = ft.Button(
            content=ft.Text(f"✍️ {tr(lang, 'ortho_check')}", color=ft.Colors.WHITE, weight=ft.FontWeight.BOLD),
            bgcolor=ft.Colors.GREEN_700 if session.can_submit else ft.Colors.GREY_700,
            disabled=not session.can_submit,
            on_click=lambda _: on_submit(),
        )
        return ft.Column([meta_line, grid, action_btn], spacing=8, horizontal_alignment=ft.CrossAxisAlignment.STRETCH)

    sm = session.get_summary()
    verdict_box = ft.Container(
        content=ft.Column([
            ft.Text(f"🎯 {tr(lang, 'ortho_res', pct=sm['accuracy_pct'], hits=sm['correct_hits'], total=sm['total'])}", size=13, weight=ft.FontWeight.BOLD, color=t_cfg["accent"]),
            ft.Text(tr(lang, sm["verdict_key"]), size=12, text_align=ft.TextAlign.CENTER),
            ft.Text(tr(lang, "round_mfo", mfo=sm["earned_mfo"]), size=12, weight=ft.FontWeight.BOLD, color=ft.Colors.GREEN_300),
            ft.Button(content=ft.Text(f"🔄 {tr(lang, 'new_round')}", color=ft.Colors.WHITE), bgcolor=ft.Colors.GREEN_700, on_click=lambda _: on_restart()),
        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=5),
        padding=10,
        bgcolor=t_cfg["card_bg"],
        border_radius=10,
        border=ft.Border.all(1, t_cfg["accent"]),
    )
    return ft.Column([meta_line, grid, verdict_box], spacing=8, horizontal_alignment=ft.CrossAxisAlignment.STRETCH)
