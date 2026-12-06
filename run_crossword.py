"""
Модуль: run_crossword.py
Назначение: Точка входа «Спок-Ворд» (Спок-семейство). Авто-подкачка пакетов, 3 режима и связь с БД МФО.
"""
import sys
import time
from pathlib import Path
import flet as ft

SHARED_CORE = Path(__file__).resolve().parent.parent / "music_box"
if SHARED_CORE.exists() and str(SHARED_CORE) not in sys.path:
    sys.path.insert(0, str(SHARED_CORE))

try:
    from spock_core.cabinet_db import SpockCabinetDB
    from spock_core.sync_client import SyncClient
    from spock_core.identity_store import IdentityStore
    HAS_SPOCK_CORE = True
except ImportError:
    HAS_SPOCK_CORE = False

from crossword_engine.spont_repo import get_round_cards, count_unseen, has_language_pack
from crossword_engine.pack_loader import sync_packs_background
from crossword_engine.blind_logic import BlindCrosswordSession
from crossword_engine.ortho_poll import build_ortho_pool, OrthoPollSession
from crossword_engine.sound_fx import play_fx
from ui_crossword.state import CW_STATE, THEMES_GALLERY
from ui_crossword.i18n_cw import tr
from ui_crossword.settings_dialog import open_settings_matryoshka, open_author_envelope
from ui_crossword.view_game import build_crossword_screen

def main(page: ft.Page):
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.padding = 6

    if HAS_SPOCK_CORE:
        db_path = str(SHARED_CORE / "spock_cabinet.db") if SHARED_CORE.exists() else "spock_cabinet.db"
        db = SpockCabinetDB(db_path=db_path)
        sync = SyncClient(db=db)
        id_store = IdentityStore(db=db, sync=sync)
        ident = id_store.get_or_create()
        CW_STATE["user_id"] = ident["user_uuid"]
        CW_STATE["recovery_seed"] = ident["recovery_seed"]
        CW_STATE["balance_mfo"] = round(float(ident["confirmed_balance"]) + float(ident["pending_mfo"]), 2)
    else:
        db, sync, id_store = None, None, None

    def _new_session():
        if CW_STATE.get("game_mode") == "ortho":
            return OrthoPollSession(build_ortho_pool(CW_STATE["lang"], CW_STATE["selected_topics"], 5), CW_STATE["slang_key"])
        return BlindCrosswordSession(get_round_cards(CW_STATE["lang"], CW_STATE["slang_key"], 4, CW_STATE["selected_topics"], CW_STATE["seen_ids"]))

    session_holder = {"s": _new_session()}
    sync_packs_background(topics=CW_STATE["selected_topics"], lang=CW_STATE["lang"])

    def _credit_mfo(earned: float):
        if earned > 0:
            CW_STATE["balance_mfo"] = round(CW_STATE["balance_mfo"] + earned, 2)
            if id_store:
                id_store.add_pending_mfo(CW_STATE["user_id"], earned)

    def handle_spend_mfo(cost: float):
        if CW_STATE.get("balance_mfo", 0.0) >= cost:
            CW_STATE["balance_mfo"] = round(CW_STATE["balance_mfo"] - cost, 2)
            CW_STATE["ad_muted_until"] = time.time() + 86400
            if id_store:
                id_store.add_pending_mfo(CW_STATE["user_id"], -cost)
            render()

    def start_new_round():
        CW_STATE.update({"edit_mode": False, "feedback_key": "msg_start", "feedback_kw": {}, "feedback_ok": True})
        session_holder["s"] = _new_session()
        render()

    def handle_swipe(direction: str):
        s = session_holder["s"]
        cur_id = s.current_card.get("id")
        ok, msg_key, msg_kw = s.swipe(direction)
        play_fx("trumpet" if ok else "kitten", enabled=CW_STATE.get("voice_on", True))
        if cur_id and direction not in ("UP", "DOWN") and ok:
            CW_STATE["seen_ids"].add(cur_id)
        CW_STATE.update({"edit_mode": direction in ("UP", "DOWN"), "feedback_key": msg_key, "feedback_kw": msg_kw, "feedback_ok": ok})
        if count_unseen(CW_STATE["selected_topics"], CW_STATE["seen_ids"]) < 4:
            sync_packs_background(topics=CW_STATE["selected_topics"], lang=CW_STATE["lang"])
        if s.is_finished:
            _credit_mfo(s.get_summary()["earned_mfo"])
        render()

    def handle_ortho_toggle(idx: int):
        session_holder["s"].toggle_index(idx)
        render()

    def handle_ortho_submit():
        s = session_holder["s"]
        s.submit()
        sm = s.get_summary()
        play_fx("trumpet" if sm["accuracy_pct"] >= 60 else "kitten", enabled=CW_STATE.get("voice_on", True))
        _credit_mfo(sm["earned_mfo"])
        render()

    def handle_save_cells(new_word: str):
        session_holder["s"].apply_cell_edit(new_word)
        CW_STATE.update({"edit_mode": False, "feedback_key": "msg_updated", "feedback_kw": {}, "feedback_ok": True})
        render()

    def toggle_sound():
        CW_STATE["voice_on"] = not CW_STATE.get("voice_on", True)
        if CW_STATE["voice_on"]:
            play_fx("trumpet", enabled=True)
        render()

    def cycle_lang():
        order = ["ru", "en", "it"]
        new_lang = order[(order.index(CW_STATE["lang"]) + 1) % len(order)]
        CW_STATE["lang"] = new_lang
        if not has_language_pack(new_lang):
            sync_packs_background(topics=CW_STATE["selected_topics"], lang=new_lang, on_updated=start_new_round)
        start_new_round()

    def show_lk_dialog():
        lang = CW_STATE["lang"]
        dlg = ft.AlertDialog(
            modal=True, title=ft.Text(tr(lang, "lk_title"), size=15, weight=ft.FontWeight.BOLD),
            content=ft.Column([
                ft.Text(f"ID: {CW_STATE['user_id']}", size=12),
                ft.Text(tr(lang, "lk_bal", bal=CW_STATE["balance_mfo"]), size=13, weight=ft.FontWeight.BOLD, color=ft.Colors.AMBER_300),
                ft.Text(tr(lang, "lk_seed", seed=CW_STATE["recovery_seed"]), size=12, color=ft.Colors.CYAN_200),
            ], tight=True, spacing=8),
            actions=[ft.TextButton(content=ft.Text(tr(lang, "close")), on_click=lambda _: page.pop_dialog())],
        )
        page.show_dialog(dlg)

    def render():
        page.controls.clear()
        real_narrow = bool(page.width and page.width < 600)
        if real_narrow:
            CW_STATE["is_mobile"] = True
        is_mob = CW_STATE["is_mobile"]
        t_cfg = THEMES_GALLERY.get(CW_STATE["theme_key"], THEMES_GALLERY["color"])
        page.title, page.theme_mode, page.bgcolor = tr(CW_STATE["lang"], "win_title"), t_cfg["mode"], t_cfg["page_bg"]

        body = build_crossword_screen(
            session=session_holder["s"], on_swipe=handle_swipe, on_save_cells=handle_save_cells,
            on_ortho_toggle=handle_ortho_toggle, on_ortho_submit=handle_ortho_submit,
            on_spend_mfo=handle_spend_mfo, on_restart=start_new_round, on_cycle_lang=cycle_lang,
            on_toggle_sound=toggle_sound, on_open_settings=lambda: open_settings_matryoshka(page, start_new_round),
            on_open_lk=show_lk_dialog, on_open_mail=lambda: open_author_envelope(page, lambda _: page.show_dialog(ft.SnackBar(content=ft.Text("✉️ OK", size=12), bgcolor=ft.Colors.GREEN_800))),
        )
        frame = ft.Container(
            content=body, width=None if real_narrow else (375 if is_mob else 880),
            height=None if real_narrow else (700 if is_mob else 560), expand=real_narrow,
            padding=10 if real_narrow else 16, bgcolor=t_cfg["frame_bg"],
            border_radius=16 if real_narrow else (26 if is_mob else 16),
            border=ft.Border.all(2 if is_mob else 1, t_cfg["accent"]),
        )
        if real_narrow:
            page.add(frame)
        else:
            side_toggle = ft.IconButton(icon=ft.Icons.DESKTOP_WINDOWS if is_mob else ft.Icons.SMARTPHONE, bgcolor=t_cfg["frame_bg"], on_click=lambda _: (CW_STATE.update({"is_mobile": not is_mob}), render()))
            page.add(ft.Row([frame, side_toggle], alignment=ft.MainAxisAlignment.CENTER, vertical_alignment=ft.CrossAxisAlignment.START, spacing=6))
        page.update()

    page.on_resize = lambda _: render()
    render()

if __name__ == "__main__":
    ft.run(main)
