"""
Модуль: ui_crossword/lk_dialog.py
Назначение: Диалог «Единый Паспорт Спок-Семейства»: просмотр баланса МФО, копирование и ввод ключа восстановления.
"""
import flet as ft
from ui_crossword.state import CW_STATE
from ui_crossword.i18n_cw import tr

def open_passport_dialog(page: ft.Page, id_store, on_synced):
    lang = CW_STATE["lang"]
    w = 270 if CW_STATE["is_mobile"] else 400
    status_txt = ft.Text("", size=11, color=ft.Colors.GREEN_300)
    seed_input = ft.TextField(
        label=tr(lang, "lk_restore_lbl"),
        hint_text="аккорд-ветер-волна-голос-струна-ритм",
        text_size=12,
        dense=True,
    )

    def copy_seed(_):
        page.set_clipboard(CW_STATE["recovery_seed"])
        status_txt.value = tr(lang, "lk_copied")
        status_txt.color = ft.Colors.CYAN_300
        page.update()

    def apply_restore(_):
        raw = seed_input.value.strip().lower()
        parts = [p for p in raw.split("-") if p.strip()]
        if len(parts) != 6:
            status_txt.value = tr(lang, "lk_bad_seed")
            status_txt.color = ft.Colors.RED_300
            page.update()
            return

        clean_seed = "-".join(parts)
        if id_store and hasattr(id_store, "recover_by_seed"):
            ident = id_store.recover_by_seed(clean_seed)
            if ident:
                CW_STATE["user_id"] = ident["user_uuid"]
                CW_STATE["recovery_seed"] = ident["recovery_seed"]
                CW_STATE["balance_mfo"] = round(float(ident["confirmed_balance"]) + float(ident["pending_mfo"]), 2)
        else:
            CW_STATE["recovery_seed"] = clean_seed

        status_txt.value = tr(lang, "lk_restored")
        status_txt.color = ft.Colors.GREEN_300
        on_synced()
        page.update()

    content_col = ft.Column([
        ft.Text(f"ID: {CW_STATE['user_id']}", size=11, color=ft.Colors.GREY_400),
        ft.Text(tr(lang, "lk_bal", bal=CW_STATE["balance_mfo"]), size=13, weight=ft.FontWeight.BOLD, color=ft.Colors.AMBER_300),
        ft.Container(
            content=ft.Column([
                ft.Text(tr(lang, "lk_seed", seed=CW_STATE["recovery_seed"]), size=12, color=ft.Colors.CYAN_200),
                ft.OutlinedButton(content=ft.Text(f"📋 {tr(lang, 'lk_copy')}", size=11), on_click=copy_seed),
            ], spacing=4),
            padding=8, bgcolor=ft.Colors.SURFACE_CONTAINER_LOW, border_radius=8,
        ),
        ft.Divider(height=1),
        seed_input,
        ft.Button(
            content=ft.Text(f"🔗 {tr(lang, 'lk_restore_btn')}", color=ft.Colors.WHITE, size=12),
            bgcolor=ft.Colors.INDIGO_700,
            on_click=apply_restore,
        ),
        status_txt,
    ], tight=True, spacing=8)

    dlg = ft.AlertDialog(
        modal=True,
        title=ft.Text(tr(lang, "lk_title"), size=15, weight=ft.FontWeight.BOLD),
        content=ft.Container(width=w, content=content_col),
        actions=[ft.TextButton(content=ft.Text(tr(lang, "close")), on_click=lambda _: page.pop_dialog())],
    )
    page.show_dialog(dlg)
