"""
Модуль: ui_crossword/board_modes.py
Назначение: Отрисовка режимов («Определение», «Термин» и Финиш раунда) с расширенным масштабом шрифта до 1.85x.
"""
import time
import flet as ft
from ui_crossword.state import CW_STATE
from ui_crossword.i18n_cw import tr
from ui_crossword.widgets_cw import swipe_btn
from crossword_engine.spont_repo import SLANG_STYLES

def _font_mult() -> float:
    pct = CW_STATE.get("font_pct", 50)
    return 0.85 + (pct / 100.0) * 1.0

def build_round_finished(session, t_cfg: dict, lang: str, on_restart) -> ft.Container:
    sm = session.get_summary()
    mult = _font_mult()
    return ft.Container(
        content=ft.Column([
            ft.Text(f"🏆 {tr(lang, 'round_done')}", size=int(18 * mult), weight=ft.FontWeight.BOLD, color=t_cfg["accent"]),
            ft.Text(tr(lang, "round_stat", score=sm["score"], hits=sm["correct_hits"], total=sm["total"]), size=int(14 * mult), color=t_cfg["text_fg"]),
            ft.Text(tr(lang, "round_mfo", mfo=sm["earned_mfo"]), size=int(15 * mult), weight=ft.FontWeight.BOLD, color=ft.Colors.GREEN_600),
            ft.Text(tr(lang, "timer_log", sec=sm["elapsed_sec"]), size=int(12 * mult), color=t_cfg["muted_fg"]),
            ft.Button(content=ft.Text(f"🔄 {tr(lang, 'new_round')}", size=int(14 * mult), color=ft.Colors.WHITE), bgcolor=ft.Colors.GREEN_700, on_click=lambda _: on_restart()),
        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=8),
        padding=16, bgcolor=t_cfg["card_bg"], border_radius=12,
    )

def build_active_board(page: ft.Page, session, t_cfg: dict, lang: str, on_swipe) -> ft.Column:
    mult = _font_mult()
    is_mob = CW_STATE["is_mobile"]
    is_inv = (CW_STATE.get("game_mode") == "inverted")
    slang_lbl = SLANG_STYLES.get(CW_STATE["slang_key"], {}).get(lang, "")
    item = session.current_card
    locked = CW_STATE.get("step_lock")
    step_ok = CW_STATE.get("step_ok")

    elapsed = round(time.time() - session.start_time, 1)
    timer_str = f" • ⏱️{elapsed}s" if CW_STATE["show_timer"] else ""
    mode_tag = tr(lang, "mode_inverted") if is_inv else slang_lbl
    meta_line = ft.Row([
        ft.Text(f"{tr(lang, 'score')}: {session.score}{timer_str}", size=int(12 * mult), weight=ft.FontWeight.BOLD, color=t_cfg["accent"]),
        ft.Text(f"[{mode_tag}] {item['dir']}", size=int(11 * mult), color=t_cfg["muted_fg"]),
    ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN)

    fb_key = CW_STATE.get("feedback_key", "msg_inv_start" if is_inv else "msg_start")
    fb_txt = tr(lang, fb_key, **CW_STATE.get("feedback_kw", {}))
    fb_color = ft.Colors.GREEN_600 if CW_STATE["feedback_ok"] else ft.Colors.RED_600
    fb_line = ft.Text(fb_txt, size=int(13 * mult), weight=ft.FontWeight.BOLD, color=fb_color, text_align=ft.TextAlign.CENTER)

    if is_inv:
        word_banner = ft.Container(
            content=ft.Text(item["word"], size=int(21 * mult), weight=ft.FontWeight.BOLD, color=t_cfg["accent"], text_align=ft.TextAlign.CENTER),
            padding=12, bgcolor=t_cfg["card_bg"], border_radius=10, border=ft.Border.all(1.5, t_cfg["accent"]),
        )
        swap = (session.index % 2 == 1)
        l_clue, r_clue = (item["fake_clue"], item["clue"]) if swap else (item["clue"], item["fake_clue"])

        def _opt_card(side: str, txt: str) -> ft.Container:
            bg, brd, txt_col = t_cfg["card_bg"], t_cfg["accent"], t_cfg["text_fg"]
            if locked == side:
                bg = ft.Colors.GREEN_700 if step_ok else ft.Colors.RED_700
                brd = ft.Colors.GREEN_400 if step_ok else ft.Colors.RED_400
                txt_col = ft.Colors.WHITE
            return ft.Container(
                content=ft.Text(txt, size=int((15 if is_mob else 16) * mult), color=txt_col, text_align=ft.TextAlign.CENTER),
                padding=14, min_height=84 if is_mob else 115, alignment=ft.Alignment.CENTER,
                bgcolor=bg, border_radius=12, border=ft.Border.all(2 if locked == side else 1.5, brd),
                expand=not is_mob, ink=(locked is None), on_click=(lambda _: on_swipe(side)) if locked is None else None,
            )

        c1, c2 = _opt_card("INV_LEFT", l_clue), _opt_card("INV_RIGHT", r_clue)
        opt_cards = ft.Column([c1, c2], spacing=8, horizontal_alignment=ft.CrossAxisAlignment.STRETCH) if is_mob else ft.Row([c1, c2], spacing=10)
        return ft.Column([meta_line, word_banner, opt_cards, fb_line], spacing=10, horizontal_alignment=ft.CrossAxisAlignment.STRETCH)

    clue_card = ft.Container(
        content=ft.Text(item["clue"], size=int((15 if is_mob else 16) * mult), color=t_cfg["text_fg"], text_align=ft.TextAlign.CENTER),
        padding=12, bgcolor=t_cfg["card_bg"], border_radius=10, border=ft.Border.all(1, t_cfg["accent"]),
    )
    word_str = session.current_ai_word
    avail_w = (page.width - 52) if (is_mob and page.width) else (310 if is_mob else 600)
    max_font = max(14, min(28, int(avail_w / (max(1, len(word_str)) * 0.85))))
    word_font = min(max_font, int((20 if is_mob else 24) * mult))

    w_bg, w_fg, w_brd = t_cfg["card_bg"], t_cfg["text_fg"], t_cfg["accent"]
    if locked is not None:
        w_bg = ft.Colors.GREEN_700 if step_ok else ft.Colors.RED_700
        w_brd = ft.Colors.GREEN_400 if step_ok else ft.Colors.RED_400
        w_fg = ft.Colors.WHITE

    word_box = ft.Container(
        content=ft.Text(" ".join(list(word_str)), size=word_font, weight=ft.FontWeight.BOLD, color=w_fg, text_align=ft.TextAlign.CENTER, max_lines=1),
        padding=ft.Padding.symmetric(horizontal=10, vertical=10), alignment=ft.Alignment.CENTER,
        bgcolor=w_bg, border_radius=10, border=ft.Border.all(2 if locked else 1.5, w_brd),
    )
    btns = ft.Row([
        swipe_btn(tr(lang, "btn_left"), ft.Icons.ARROW_BACK, True, ft.Colors.RED_800, (lambda _: on_swipe("LEFT")) if locked is None else None),
        swipe_btn(tr(lang, "btn_right"), ft.Icons.ARROW_FORWARD, True, ft.Colors.GREEN_700, (lambda _: on_swipe("RIGHT")) if locked is None else None),
    ], spacing=8)
    return ft.Column([meta_line, clue_card, word_box, fb_line, btns], spacing=9, horizontal_alignment=ft.CrossAxisAlignment.STRETCH)
