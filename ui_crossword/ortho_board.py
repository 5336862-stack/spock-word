"""
Модуль: ui_crossword/ortho_board.py
Назначение: Отрисовка игрового поля и результатов режима «Спок-опрос» (Орфография).
"""
import flet as ft
from ui_crossword.state import CW_STATE
from ui_crossword.i18n_cw import tr
from ui_crossword.board_modes import _font_mult

def build_ortho_board(session, t_cfg: dict, lang: str, on_toggle_idx, on_submit, on_restart) -> ft.Column:
    scale = _font_mult()
    is_mob = CW_STATE["is_mobile"]

    meta_line = ft.Row([
        ft.Text(
            tr(lang, "ortho_picked", cur=len(session.selected), req=session.target_count),
            size=int((11 if is_mob else 12) * scale),
            weight=ft.FontWeight.BOLD,
            color=t_cfg["accent"],
        ),
        ft.Text(tr(lang, "ortho_task", req=session.target_count), size=int((10 if is_mob else 11) * scale), color=t_cfg["muted_fg"]),
    ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN)

    rows = []
    opts = session.options
    for r in range(0, len(opts), 2):
        pair_widgets = []
        for opt in opts[r:r + 2]:
            idx = opt["idx"]
            is_sel = idx in session.selected
            bg = t_cfg["card_bg"]
            brd = t_cfg["accent"]
            fg = t_cfg["text_fg"]
            badge = "☑️" if is_sel else "⬜"

            if session.is_finished:
                if is_sel and opt["is_correct"]:
                    bg, brd, fg, badge = ft.Colors.GREEN_800, ft.Colors.GREEN_400, ft.Colors.WHITE, "✅"
                elif is_sel and not opt["is_correct"]:
                    bg, brd, fg, badge = ft.Colors.RED_800, ft.Colors.RED_400, ft.Colors.WHITE, "❌"
                elif not is_sel and opt["is_correct"]:
                    bg, brd, fg, badge = ft.Colors.INDIGO_800, ft.Colors.CYAN_300, ft.Colors.WHITE, "💡"
                else:
                    badge = "➖"
            elif is_sel:
                bg, fg = ft.Colors.INDIGO_700, ft.Colors.WHITE

            sub = f"→ {opt['correct_word']}" if (session.is_finished and not opt["is_correct"]) else opt["hint"]
            tile = ft.Container(
                content=ft.Column([
                    ft.Row([
                        ft.Text(badge, size=12),
                        ft.Text(opt["text"], size=int((12 if is_mob else 14) * scale), weight=ft.FontWeight.BOLD, color=fg, expand=True),
                    ], spacing=4),
                    ft.Text(sub, size=int((9 if is_mob else 10) * scale), color=fg),
                ], spacing=2),
                padding=ft.Padding.symmetric(horizontal=8, vertical=6),
                bgcolor=bg, border_radius=8,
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
            ft.Text(f"🎯 {tr(lang, 'ortho_res', pct=sm['accuracy_pct'], hits=sm['correct_hits'], total=sm['total'])}", size=int(13 * scale), weight=ft.FontWeight.BOLD, color=t_cfg["accent"]),
            ft.Text(tr(lang, sm["verdict_key"]), size=int(12 * scale), color=t_cfg["text_fg"], text_align=ft.TextAlign.CENTER),
            ft.Text(tr(lang, "round_mfo", mfo=sm["earned_mfo"]), size=int(12 * scale), weight=ft.FontWeight.BOLD, color=ft.Colors.GREEN_600),
            ft.Button(content=ft.Text(f"🔄 {tr(lang, 'new_round')}", color=ft.Colors.WHITE), bgcolor=ft.Colors.GREEN_700, on_click=lambda _: on_restart()),
        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=5),
        padding=10, bgcolor=t_cfg["card_bg"], border_radius=10, border=ft.Border.all(1, t_cfg["accent"]),
    )
    return ft.Column([meta_line, grid, verdict_box], spacing=8, horizontal_alignment=ft.CrossAxisAlignment.STRETCH)
