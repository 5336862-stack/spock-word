'''
Модуль: run_crossword.py
Назначение: Точка входа Кроссворда (Спок-семейство). Переключатель Десктоп/Смартфон и связь с БД МФО.
'''
import sys
from pathlib import Path
import flet as ft

# Подключаем общее ядро семейства (если лежит в соседней папке или внутри проекта)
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

from crossword_engine.spont_repo import get_round_cards
from crossword_engine.blind_logic import BlindCrosswordSession
from ui_crossword.state import CW_STATE, THEMES_GALLERY
from ui_crossword.settings_dialog import open_settings_matryoshka, open_author_envelope
from ui_crossword.view_game import build_crossword_screen


def main(page: ft.Page):
    page.title = "Слепой Кроссворд — Семейство Оазис"
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.vertical_alignment = ft.MainAxisAlignment.CENTER

    # Подключение к единой БД МФО семейства (общая с МузБоксом!)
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

    session_holder = {"s": BlindCrosswordSession(get_round_cards(CW_STATE["lang"], CW_STATE["slang_key"], 4))}

    def notify(msg: str, color=ft.Colors.INDIGO_800):
        page.show_dialog(ft.SnackBar(content=ft.Text(msg, size=12), bgcolor=color))

    def start_new_round():
        CW_STATE["edit_mode"] = False
        CW_STATE["feedback_msg"] = "Новый раунд из 4 слов! Свайпай или жми кнопки."
        CW_STATE["feedback_ok"] = True
        session_holder["s"] = BlindCrosswordSession(get_round_cards(CW_STATE["lang"], CW_STATE["slang_key"], 4))
        render()

    def handle_swipe(direction: str):
        s = session_holder["s"]
        if direction in ("UP", "DOWN"):
            s.swipe(direction)
            CW_STATE["edit_mode"] = True
            CW_STATE["feedback_msg"] = "🐱 Ручная правка клеток (-1). Введите слово и нажмите ОК."
            CW_STATE["feedback_ok"] = False
            render()
            return

        ok, msg, moved_next = s.swipe(direction)
        CW_STATE["edit_mode"] = False
        CW_STATE["feedback_msg"] = msg
        CW_STATE["feedback_ok"] = ok

        if s.is_finished:
            earned = s.get_summary()["earned_mfo"]
            if earned > 0:
                CW_STATE["balance_mfo"] = round(CW_STATE["balance_mfo"] + earned, 2)
                if id_store:
                    id_store.add_pending_mfo(CW_STATE["user_id"], earned)
        render()

    def handle_save_cells(new_word: str):
        session_holder["s"].apply_cell_edit(new_word)
        CW_STATE["edit_mode"] = False
        CW_STATE["feedback_msg"] = "Буквы в клетках обновлены! Жми «➡️ В точку!»"
        CW_STATE["feedback_ok"] = True
        render()

    def cycle_lang():
        order = ["ru", "en", "it"]
        cur = CW_STATE["lang"]
        CW_STATE["lang"] = order[(order.index(cur) + 1) % len(order)]
        start_new_round()

    def show_lk_dialog():
        dlg = ft.AlertDialog(
            modal=True,
            title=ft.Text("👤 Единый Паспорт Спок-Семейства", size=15, weight=ft.FontWeight.BOLD),
            content=ft.Column([
                ft.Text(f"ID: {CW_STATE['user_id']}", size=12),
                ft.Text(f"Общий баланс МФО (Кроссворд + МузБокс): {CW_STATE['balance_mfo']}", size=13, weight=ft.FontWeight.BOLD, color=ft.Colors.AMBER_300),
                ft.Text(f"Ключ восстановления:\n{CW_STATE['recovery_seed']}", size=12, color=ft.Colors.CYAN_200),
            ], tight=True, spacing=8),
            actions=[ft.TextButton(content=ft.Text("Закрыть"), on_click=lambda _: page.pop_dialog())],
        )
        page.show_dialog(dlg)

    def render():
        page.controls.clear()
        is_mob = CW_STATE["is_mobile"]
        t_cfg = THEMES_GALLERY.get(CW_STATE["theme_key"], THEMES_GALLERY["color"])
        page.theme_mode, page.bgcolor = t_cfg["mode"], t_cfg["page_bg"]

        body = build_crossword_screen(
            session=session_holder["s"],
            on_swipe=handle_swipe,
            on_save_cells=handle_save_cells,
            on_restart=start_new_round,
            on_cycle_lang=cycle_lang,
            on_open_settings=lambda: open_settings_matryoshka(page, start_new_round),
            on_open_lk=show_lk_dialog,
            on_open_mail=lambda: open_author_envelope(page, lambda txt: notify("✉️ Письмо отправлено автору!", ft.Colors.GREEN_800)),
        )

        # Иконка-переключатель Десктоп <-> Смартфон сбоку от рамки (как в МузБоксе)
        side_toggle = ft.IconButton(
            icon=ft.Icons.DESKTOP_WINDOWS if is_mob else ft.Icons.SMARTPHONE,
            bgcolor=t_cfg["frame_bg"],
            tooltip="Переключить вид: Десктоп / Смартфон",
            on_click=lambda _: (CW_STATE.update({"is_mobile": not is_mob}), render()),
        )

        frame = ft.Container(
            content=body,
            width=375 if is_mob else 880,
            height=700 if is_mob else 560,
            padding=16,
            bgcolor=t_cfg["frame_bg"],
            border_radius=26 if is_mob else 16,
            border=ft.Border.all(3 if is_mob else 1, t_cfg["accent"]),
        )
        page.add(ft.Row([frame, side_toggle], alignment=ft.MainAxisAlignment.CENTER, vertical_alignment=ft.CrossAxisAlignment.START, spacing=6))
        page.update()

    render()


if __name__ == "__main__":
    ft.run(main)
