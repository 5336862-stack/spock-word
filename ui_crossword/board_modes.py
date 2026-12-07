"""
Модуль: ui_crossword/board_modes.py
Назначение: Отрисовка игровых режимов (Классический, «Наизнанку» и Финиш раунда) с сенсорными свайпами.
"""
import time
import flet as ft
from ui_crossword.state import CW_STATE
from ui_crossword.i18n_cw import tr
from ui_crossword.widgets_cw import swipe_btn
from crossword_engine.spont_repo import SLANG_STYLES

def _wrap_swipe(content: ft.Control, on_swipe, is_inv: bool = False) -> ft.GestureDetector:
    def _on_h(e: ft.DragEndEvent):
        vx = getattr(e, "primary_velocity", 0) or 0
        if vx > 150:
            on_swipe("INV_RIGHT" if is_inv else "RIGHT")
        elif vx < -150:
            on_swipe("INV_LEFT" if is_inv else "LEFT")

    def _on_v(e: ft.DragEndEvent):
        if is_inv:
            return
        vy = getattr(e, "primary_velocity", 0) or 0
        if vy < -150:
            on_swipe("UP")
        elif vy > 150:
            on_swipe("DOWN")

    return ft.GestureDetector(content=content, on_horizontal_drag_end=_on_h, on_vertical_drag_end=_on_v)

def build_round_finished(session, t_cfg: dict, lang: str, on_restart) -> ft.Container:
    sm = session.get_summary()
    return ft.Container(
        content=ft.Column([
            ft.Text(f"🏆 {tr(lang, 'round_done')}", size=18, weight=ft.FontWeight.BOLD, color=t_cfg["accent"]),
            ft.Text(tr(lang, "round_stat", score=sm["score"], hits=sm["correct_hits"], total=sm["total"]), size=13),
            ft.Text(tr(lang, "round_mfo", mfo=sm["earned_mfo"]), size=14, weight=ft.FontWeight.BOLD, color=ft.Colors.GREEN_300),
            ft.Text(tr(lang, "timer_log", sec=sm["elapsed_sec"]), size=11, color=ft.Colors.GREY_400),
            ft.Button(content=ft.Text(f"🔄 {tr(lang, 'new_round')}", color=ft.Colors.WHITE), bgcolor=ft.Colors.GREEN_700, on_click=lambda _: on_restart()),
        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=8),
        padding=16, bgcolor=t_cfg["card_bg"], border_radius=12,
    )

def build_active_board(session, t_cfg: dict, lang: str, on_swipe, on_save_cells) -> ft.Column:
    scale, is_mob = CW_STATE["font_scale"], CW_STATE["is_mobile"]
    is_inv = (CW_STATE.get("game_mode") == "inverted")
    slang_lbl = SLANG_STYLES.get(CW_STATE["slang_key"], {}).get(lang, "")
    item = session.current_card

    elapsed = round(time.time() - session.start_time, 1)
    timer_str = f" • ⏱️{elapsed}s" if CW_STATE["show_timer"] else ""
    mode_tag = tr(lang, "mode_inverted") if is_inv else slang_lbl
    meta_line = ft.Row([
        ft.Text(f"{tr(lang, 'score')}: {session.score}{timer_str}", size=12, weight=ft.FontWeight.BOLD, color=t_cfg["accent"]),
        ft.Text(f"[{mode_tag}] {item['dir']}", size=11, color=ft.Colors.GREY_400),
    ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN)

    fb_txt = tr(lang, CW_STATE.get("feedback_key", "msg_start"), **CW_STATE.get("feedback_kw", {}))
    fb_line = ft.Text(fb_txt, size=12, color=ft.Colors.GREEN_300 if CW_STATE["feedback_ok"] else ft.Colors.RED_300, text_align=ft.TextAlign.CENTER)

    if is_inv:
        word_banner = _wrap_swipe(ft.Container(content=ft.Text(item["word"], size=int(20 * scale), weight=ft.FontWeight.BOLD, color=t_cfg["accent"], text_align=ft.TextAlign.CENTER), padding=12, bgcolor=t_cfg["card_bg"], border_radius=10, border=ft.Border.all(1, t_cfg["accent"])), on_swipe, True)
        swap = (session.index % 2 == 1)
        l_clue, r_clue = (item["fake_clue"], item["clue"]) if swap else (item["clue"], item["fake_clue"])
        opt_cards = ft.Row([
            ft.Container(content=ft.Text(l_clue, size=12), padding=10, bgcolor=ft.Colors.SURFACE_CONTAINER_HIGH, border_radius=8, expand=True, ink=True, on_click=lambda _: on_swipe("INV_LEFT")),
            ft.Container(content=ft.Text(r_clue, size=12), padding=10, bgcolor=ft.Colors.SURFACE_CONTAINER_HIGH, border_radius=8, expand=True, ink=True, on_click=lambda _: on_swipe("INV_RIGHT")),
        ], spacing=6)
        btns = ft.Row([swipe_btn(tr(lang, "inv_left"), ft.Icons.ARROW_BACK, True, ft.Colors.INDIGO_700, lambda _: on_swipe("INV_LEFT")), swipe_btn(tr(lang, "inv_right"), ft.Icons.ARROW_FORWARD, True, ft.Colors.INDIGO_700, lambda _: on_swipe("INV_RIGHT"))], spacing=6)
        return ft.Column([meta_line, word_banner, opt_cards, fb_line, btns], spacing=8, horizontal_alignment=ft.CrossAxisAlignment.STRETCH)

    clue_card = _wrap_swipe(ft.Container(content=ft.Text(item["clue"], size=int((14 if is_mob else 15) * scale), text_align=ft.TextAlign.CENTER), padding=12, bgcolor=t_cfg["card_bg"], border_radius=10, border=ft.Border.all(1, t_cfg["accent"])), on_swipe, False)
    w_len = max(1, len(session.current_ai_word))
    cw = min(26, max(18, 300 // w_len)) if is_mob else 30
    ch_h = (cw + 6) if is_mob else 36
    cell_font = int((13 if (is_mob and w_len > 11) else (16 if is_mob else 20)) * scale)
    cells_row = _wrap_swipe(ft.Row([ft.Container(content=ft.Text(ch, size=cell_font, weight=ft.FontWeight.BOLD), width=cw, height=ch_h, alignment=ft.Alignment.CENTER, bgcolor=ft.Colors.SURFACE_CONTAINER_HIGHEST, border_radius=5, border=ft.Border.all(1, t_cfg["accent"])) for ch in session.current_ai_word], alignment=ft.MainAxisAlignment.CENTER, wrap=False, spacing=2 if (is_mob and w_len > 11) else 3), on_swipe, False)
    cell_input = ft.TextField(value=session.current_ai_word, text_align=ft.TextAlign.CENTER, capitalization=ft.TextCapitalization.CHARACTERS, expand=True, dense=True)
    edit_panel = ft.Row([cell_input, ft.Button(content=ft.Text("OK", color=ft.Colors.WHITE), bgcolor=ft.Colors.GREEN_700, on_click=lambda _: on_save_cells(cell_input.value))], visible=CW_STATE["edit_mode"], spacing=6)

    btns = ft.Column([
        ft.Row([swipe_btn(tr(lang, "btn_left"), ft.Icons.ARROW_BACK, True, ft.Colors.RED_900, lambda _: on_swipe("LEFT")), swipe_btn(tr(lang, "btn_right"), ft.Icons.ARROW_FORWARD, True, ft.Colors.GREEN_800, lambda _: on_swipe("RIGHT"))], spacing=6),
        ft.Row([swipe_btn(tr(lang, "btn_up"), ft.Icons.ARROW_UPWARD, False, ft.Colors.SURFACE_CONTAINER_HIGH, lambda _: on_swipe("UP")), swipe_btn(tr(lang, "btn_down"), ft.Icons.ARROW_DOWNWARD, False, ft.Colors.SURFACE_CONTAINER_HIGH, lambda _: on_swipe("DOWN"))], spacing=6),
    ], spacing=6)
    return ft.Column([meta_line, clue_card, cells_row, edit_panel, fb_line, btns], spacing=8, horizontal_alignment=ft.CrossAxisAlignment.STRETCH)
