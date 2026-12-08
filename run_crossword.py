"""
Модуль: run_crossword.py
Назначение: Точка входа «Спок-Ворд» (Спок-семейство). Авто-подкачка, автосохранение настроек, 3 режима, TTS и БД МФО.
"""
import asyncio
import sys
import time
from pathlib import Path
import flet as ft

_CANDIDATES = [Path(__file__).resolve().parent.parent / "music_box", Path(r"D:\A_\A\_Obmen___\_MuzAvtomat\music_box")]
SHARED_CORE = next((p for p in _CANDIDATES if p.exists()), _CANDIDATES[0])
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
from crossword_engine.pack_loader import sync_packs_background, load_cached_ads
from crossword_engine.prefs_store import load_user_prefs, save_user_prefs
from crossword_engine.blind_logic import BlindCrosswordSession
from crossword_engine.ortho_poll import build_ortho_pool, OrthoPollSession
from crossword_engine.sound_fx import play_fx, speak_text
from ui_crossword.state import CW_STATE, THEMES_GALLERY
from ui_crossword.i18n_cw import tr
from ui_crossword.settings_dialog import open_settings_matryoshka
from ui_crossword.author_dialog import open_author_envelope
from ui_crossword.lk_dialog import open_passport_dialog
from ui_crossword.view_game import build_crossword_screen

def main(page: ft.Page):
    page.horizontal_alignment, page.vertical_alignment = ft.CrossAxisAlignment.CENTER, ft.MainAxisAlignment.CENTER
    page.window.width, page.window.height = 460, 675
    load_user_prefs(CW_STATE)
    CW_STATE["remote_ads"] = load_cached_ads()

    if HAS_SPOCK_CORE:
        db = SpockCabinetDB(db_path=str(SHARED_CORE / "spock_cabinet.db") if SHARED_CORE.exists() else "spock_cabinet.db")
        id_store = IdentityStore(db=db, sync=SyncClient(db=db))
        ident = id_store.get_or_create()
        CW_STATE["user_id"], CW_STATE["recovery_seed"] = ident["user_uuid"], ident["recovery_seed"]
        CW_STATE["balance_mfo"] = round(float(ident["confirmed_balance"]) + float(ident["pending_mfo"]), 2)
    else:
        id_store = None

    def _new_session():
        if CW_STATE.get("game_mode") == "ortho":
            return OrthoPollSession(build_ortho_pool(CW_STATE["lang"], CW_STATE["selected_topics"], 5), CW_STATE["slang_key"])
        return BlindCrosswordSession(get_round_cards(CW_STATE["lang"], CW_STATE["slang_key"], 4, CW_STATE["selected_topics"], CW_STATE["seen_ids"]))

    session_holder = {"s": _new_session()}
    sync_packs_background(topics=CW_STATE["selected_topics"], lang=CW_STATE["lang"], on_ads=lambda a: CW_STATE.update({"remote_ads": a}))

    def _speak_current():
        s = session_holder["s"]
        if not CW_STATE.get("tts_on") or s.is_finished:
            return
        if CW_STATE.get("game_mode") == "ortho":
            speak_text(tr(CW_STATE["lang"], "ortho_task", req=s.target_count), CW_STATE["lang"], True)
        elif CW_STATE.get("game_mode") == "inverted":
            c = s.current_card
            speak_text(f"{c['word']}. {c['clue']}. {c['fake_clue']}", CW_STATE["lang"], True)
        else:
            speak_text(f"{s.current_card['clue']}. {s.current_ai_word}", CW_STATE["lang"], True)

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
        save_user_prefs(CW_STATE)
        init_k = "msg_inv_start" if CW_STATE.get("game_mode") == "inverted" else "msg_start"
        CW_STATE.update({"feedback_key": init_k, "feedback_kw": {}, "feedback_ok": True, "step_lock": None, "step_ok": None})
        session_holder["s"] = _new_session()
        render()
        _speak_current()

    async def _advance_after_pause(s, cur_id):
        await asyncio.sleep(0.95)
        if session_holder["s"] is not s:
            return
        s.advance_next()
        if cur_id:
            CW_STATE["seen_ids"].add(cur_id)
        init_k = "msg_inv_start" if CW_STATE.get("game_mode") == "inverted" else "msg_start"
        CW_STATE.update({"step_lock": None, "step_ok": None, "feedback_key": init_k, "feedback_kw": {}, "feedback_ok": True})
        if count_unseen(CW_STATE["selected_topics"], CW_STATE["seen_ids"]) < 4:
            sync_packs_background(topics=CW_STATE["selected_topics"], lang=CW_STATE["lang"], on_ads=lambda a: CW_STATE.update({"remote_ads": a}))
        if s.is_finished:
            _credit_mfo(s.get_summary()["earned_mfo"])
        render()
        _speak_current()

    def handle_swipe(direction: str):
        s = session_holder["s"]
        if CW_STATE.get("step_lock") is not None or s.is_finished:
            return
        cur_id = s.current_card.get("id")
        ok, msg_key, msg_kw = s.eval_choice(direction)
        play_fx("trumpet" if ok else "kitten", enabled=CW_STATE.get("voice_on", False))
        speak_text(tr(CW_STATE["lang"], msg_key, **msg_kw), CW_STATE["lang"], CW_STATE.get("tts_on", False))
        CW_STATE.update({"step_lock": direction, "step_ok": ok, "feedback_key": msg_key, "feedback_kw": msg_kw, "feedback_ok": ok})
        render()
        page.run_task(_advance_after_pause, s, cur_id)

    def handle_ortho_toggle(idx: int):
        session_holder["s"].toggle_index(idx)
        render()

    def handle_ortho_submit():
        s = session_holder["s"]
        s.submit()
        sm = s.get_summary()
        play_fx("trumpet" if sm["accuracy_pct"] >= 60 else "kitten", enabled=CW_STATE.get("voice_on", False))
        speak_text(tr(CW_STATE["lang"], sm["verdict_key"]), CW_STATE["lang"], CW_STATE.get("tts_on", False))
        _credit_mfo(sm["earned_mfo"])
        render()

    def cycle_lang():
        order = ["ru", "en", "it"]
        CW_STATE["lang"] = order[(order.index(CW_STATE["lang"]) + 1) % len(order)]
        if not has_language_pack(CW_STATE["lang"]):
            sync_packs_background(topics=CW_STATE["selected_topics"], lang=CW_STATE["lang"], on_updated=start_new_round, on_ads=lambda a: CW_STATE.update({"remote_ads": a}))
        start_new_round()

    def render():
        page.controls.clear()
        is_native_mob = page.platform in (ft.PagePlatform.ANDROID, ft.PagePlatform.IOS)
        real_narrow = is_native_mob or bool(page.width and page.width < 600)
        if real_narrow:
            CW_STATE["is_mobile"] = True
        is_mob = CW_STATE["is_mobile"]
        t_cfg = THEMES_GALLERY.get(CW_STATE["theme_key"], THEMES_GALLERY["bright_color"])
        page.padding, page.title, page.theme_mode = (0 if real_narrow else 6), tr(CW_STATE["lang"], "win_title"), t_cfg["mode"]
        page.bgcolor = t_cfg["frame_bg"] if real_narrow else t_cfg["page_bg"]

        open_mail = lambda: open_author_envelope(page, lambda _: page.show_dialog(ft.SnackBar(content=ft.Text("✉️ OK", size=12), bgcolor=ft.Colors.GREEN_800)))
        body = build_crossword_screen(
            page=page, session=session_holder["s"], on_swipe=handle_swipe,
            on_ortho_toggle=handle_ortho_toggle, on_ortho_submit=handle_ortho_submit,
            on_spend_mfo=handle_spend_mfo, on_restart=start_new_round, on_cycle_lang=cycle_lang,
            on_open_settings=lambda: open_settings_matryoshka(page, start_new_round, open_mail, session_holder["s"]),
            on_open_lk=lambda: open_passport_dialog(page, id_store, render),
        )
        if real_narrow:
            page.floating_action_button = None
            top_pad = 30 if is_native_mob else 8
            page.add(ft.SafeArea(content=ft.Container(content=body, expand=True, padding=ft.Padding(left=10, right=10, top=top_pad, bottom=8), bgcolor=t_cfg["frame_bg"]), expand=True))
        else:
            frame = ft.Container(content=body, width=375 if is_mob else 880, height=610 if is_mob else 540, padding=14, bgcolor=t_cfg["frame_bg"], border_radius=24 if is_mob else 16, border=ft.Border.all(2 if is_mob else 1, t_cfg["accent"]))
            page.floating_action_button = ft.FloatingActionButton(icon=ft.Icons.DESKTOP_WINDOWS if is_mob else ft.Icons.SMARTPHONE, mini=True, bgcolor=t_cfg["frame_bg"], on_click=lambda _: (CW_STATE.update({"is_mobile": not is_mob}), render()))
            page.add(frame)
        page.update()

    page.on_resize = lambda _: render()
    render()

if __name__ == "__main__":
    ft.run(main)
