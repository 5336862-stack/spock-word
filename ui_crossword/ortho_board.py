"""
Модуль: ui_crossword/ortho_board.py
Назначение: Отрисовка игрового поля «Спок-опрос» (Орфография) и контрастного блока результата.
"""
import flet as ft
from ui_crossword.state import CW_STATE
from ui_crossword.i18n_cw import tr
from ui_crossword.board_modes import _font_mult

def build_ortho_board(session, t_cfg: dict, lang: str, on_toggle_idx, on_submit, on_restart) -> ft.Column:
    scale = _font_mult()
    is_mob = CW_STATE["is_mobile"]

    meta_line = ft.Row([
        ft.Text(tr(lang, "ortho_task", req=session.target_count), size=int((11 if is_mob else 12) * scale), weight=ft.FontWeight.W_600, color=t_cfg["muted_fg"]),
        ft.Text(f"# {len(session.selected)}/{session.target_count}", size=int((12 if is_mob else 13) * scale), weight=ft.FontWeight.BOLD, color=t_cfg["accent"]),
    ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN)

    rows = []
    opts = session.options
    for r in range(0, len(opts), 2):
        pair_widgets = []
        for opt in opts[r:r + 2]:
            idx = opt["idx"]
            is_sel = idx in session.selected
            bg, brd, fg = t_cfg["card_bg"], t_cfg["accent"], t_cfg["text_fg"]
            prefix = "✓ " if is_sel else ""

            if session.is_finished:
                if is_sel and opt["is_correct"]:
                    bg, brd, fg, prefix = ft.Colors.GREEN_800, ft.Colors.GREEN_400, ft.Colors.WHITE, "✅ "
                elif is_sel and not opt["is_correct"]:
                    bg, brd, fg, prefix = ft.Colors.RED_800, ft.Colors.RED_400, ft.Colors.WHITE, "❌ "
                elif not is_sel and opt["is_correct"]:
                    bg, brd, fg, prefix = ft.Colors.INDIGO_800, ft.Colors.CYAN_300, ft.Colors.WHITE, "💡 "
                else:
                    prefix = ""
            elif is_sel:
                bg, fg = ft.Colors.INDIGO_700, ft.Colors.WHITE

            show_fix = (session.is_finished and not opt["is_correct"])
            col_items = [ft.Text(f"{prefix}{opt['text']}", size=int((13 if is_mob else 15) * scale), weight=ft.FontWeight.BOLD, color=fg, text_align=ft.TextAlign.CENTER)]
            if show_fix:
                col_items.append(ft.Text(f"→ {opt['correct_word']}", size=int((10 if is_mob else 11) * scale), color=fg, text_align=ft.TextAlign.CENTER))

            tile = ft.Container(
                content=ft.Column(col_items, spacing=2, horizontal_alignment=ft.CrossAxisAlignment.CENTER),
                padding=ft.Padding.symmetric(horizontal=8, vertical=10), alignment=ft.Alignment.CENTER,
                bgcolor=bg, border_radius=9, border=ft.Border.all(2 if is_sel else 1, brd),
                expand=True, ink=not session.is_finished,
                on_click=(lambda _, i=idx: on_toggle_idx(i)) if not session.is_finished else None,
            )
            pair_widgets.append(tile)
        rows.append(ft.Row(pair_widgets, spacing=6))

    grid = ft.Column(rows, spacing=6)

    if not session.is_finished:
        action_btn = ft.Button(
            content=ft.Text(f"✍️ {tr(lang, 'ortho_check')}", size=int(13 * scale), color=ft.Colors.WHITE, weight=ft.FontWeight.BOLD),
            bgcolor=ft.Colors.GREEN_700 if session.can_submit else ft.Colors.GREY_700,
            disabled=not session.can_submit,
            on_click=lambda _: on_submit(),
        )
        return ft.Column([meta_line, grid, action_btn], spacing=8, horizontal_alignment=ft.CrossAxisAlignment.STRETCH)

    sm = session.get_summary()
    verdict_box = ft.Container(
        content=ft.Column([
            ft.Text(f"🎯 {tr(lang, 'ortho_res', pct=sm['accuracy_pct'], hits=sm['correct_hits'], total=sm['total'])}", size=int(14 * scale), weight=ft.FontWeight.BOLD, color=t_cfg["accent"]),
            ft.Text(tr(lang, sm["verdict_key"]), size=int(12 * scale), color=t_cfg["ad_fg"], text_align=ft.TextAlign.CENTER),
            ft.Text(tr(lang, "round_mfo", mfo=sm["earned_mfo"]), size=int(13 * scale), weight=ft.FontWeight.BOLD, color=ft.Colors.GREEN_600),
            ft.Button(content=ft.Text(f"🔄 {tr(lang, 'new_round')}", size=int(13 * scale), color=ft.Colors.WHITE), bgcolor=ft.Colors.GREEN_700, on_click=lambda _: on_restart()),
        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=6),
        padding=12, bgcolor=t_cfg["ad_bg"], border_radius=12, border=ft.Border.all(2, t_cfg["accent"]),
    )
    return ft.Column([meta_line, grid, verdict_box], spacing=8, horizontal_alignment=ft.CrossAxisAlignment.STRETCH)
