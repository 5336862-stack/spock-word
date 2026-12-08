"""
Модуль: ui_crossword/slang_vote.py
Назначение: Мастер нового сленга (плашки 3 из 6 с рисованной галочкой ✓, проверка ввода, подтверждение и отправка).
"""
from urllib.parse import quote
import flet as ft
from ui_crossword.state import CW_STATE, AUTHOR_CONTACTS
from ui_crossword.i18n_cw import tr
from ui_crossword.widgets_cw import open_ext_url

def _open_thanks_dialog(page: ft.Page, lang: str, mult: float, custom_name: str):
    is_mob = CW_STATE["is_mobile"]
    w = min(page.width - 36, 340) if (is_mob and page.width) else 390
    dlg = ft.AlertDialog(
        modal=True,
        title=ft.Text(tr(lang, "slang_thanks_t"), size=int(15 * mult), weight=ft.FontWeight.BOLD, color=ft.Colors.GREEN_400),
        content=ft.Container(
            width=w,
            content=ft.Column([
                ft.Text(tr(lang, "slang_thanks_b", name=custom_name), size=int(12 * mult)),
                ft.OutlinedButton(content=ft.Text(tr(lang, "slang_open_site"), size=int(12 * mult)), on_click=lambda _: open_ext_url(page, "https://coperpetuum.ru")),
            ], tight=True, spacing=10),
        ),
        actions=[ft.Button(content=ft.Text(tr(lang, "close"), color=ft.Colors.WHITE), bgcolor=ft.Colors.GREEN_700, on_click=lambda _: page.pop_dialog())],
    )
    page.show_dialog(dlg)

def build_custom_slang_wizard(page: ft.Page, lang: str, mult: float, on_cancel) -> ft.Container:
    picked, confirm_step = set(), {"armed": False}
    warn_box = ft.Container(
        visible=False, padding=ft.Padding.symmetric(horizontal=10, vertical=6), border_radius=8,
        bgcolor=ft.Colors.RED_900, border=ft.Border.all(1, ft.Colors.AMBER_300),
        content=ft.Text("⚠️ Введите СВОЙ СЛЕНГ!", size=int(12 * mult), weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE),
    )
    name_tf = ft.TextField(
        label=tr(lang, "slang_input"), dense=True, text_size=int(12 * mult),
        color=ft.Colors.WHITE, label_style=ft.TextStyle(color=ft.Colors.AMBER_200),
        border_color=ft.Colors.AMBER_300, focused_border_color=ft.Colors.AMBER_400,
    )
    poll_title = ft.Text(tr(lang, "slang_poll"), size=int(12 * mult), weight=ft.FontWeight.BOLD, color=ft.Colors.AMBER_200)
    poll_count = ft.Text("# 0/3", size=int(12 * mult), weight=ft.FontWeight.BOLD, color=ft.Colors.AMBER_300)
    poll_hdr = ft.Row([poll_title, poll_count], alignment=ft.MainAxisAlignment.SPACE_BETWEEN)
    tiles_col = ft.Column(spacing=5)
    send_txt = ft.Text(f"📨 {tr(lang, 'slang_send')}", color=ft.Colors.WHITE, weight=ft.FontWeight.BOLD, size=int(12 * mult))
    send_btn = ft.Button(content=send_txt, bgcolor=ft.Colors.GREY_700, disabled=True)

    def _six_labels() -> list[str]:
        user_w = name_tf.value.strip() or tr(lang, "slang_default")
        base = [tr(lang, f"pre_{k}").split(" ", 1)[-1] for k in ("business", "youth", "mocking", "romantic")]
        tail = tr(lang, "pre_custom").split(" ", 1)[-1].split(",")[0]
        return [f"✨ {user_w}"] + base + [tail]

    def _refresh():
        poll_count.value = f"# {len(picked)}/3"
        has_votes = (len(picked) == 3)
        if not has_votes:
            confirm_step["armed"] = False
        send_btn.disabled = not has_votes
        if not has_votes:
            send_btn.bgcolor, send_txt.value = ft.Colors.GREY_700, f"📨 {tr(lang, 'slang_send')}"
        elif confirm_step["armed"]:
            send_btn.bgcolor, send_txt.value = ft.Colors.DEEP_ORANGE_700, f"⚠️ {tr(lang, 'slang_confirm')}"
        else:
            send_btn.bgcolor, send_txt.value = ft.Colors.GREEN_700, f"📨 {tr(lang, 'slang_send')}"

        pills = [
            ft.Container(
                content=ft.Text(f"{'✓ ' if i in picked else ''}{lbl}", size=int(11 * mult), weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE if i in picked else "#3B0764", text_align=ft.TextAlign.CENTER),
                padding=ft.Padding.symmetric(horizontal=6, vertical=6), border_radius=8, expand=True, alignment=ft.Alignment.CENTER,
                bgcolor=ft.Colors.TEAL_600 if i in picked else ft.Colors.PURPLE_100,
                border=ft.Border.all(2 if i in picked else 1, ft.Colors.AMBER_300 if i in picked else ft.Colors.PURPLE_300),
                ink=True, on_click=lambda _, idx=i: _toggle(idx),
            ) for i, lbl in enumerate(_six_labels())
        ]
        tiles_col.controls = [ft.Row(pills[i:i + 2], spacing=6) for i in range(0, len(pills), 2)]

    def _toggle(idx: int):
        confirm_step["armed"] = False
        picked.remove(idx) if idx in picked else (picked.add(idx) if len(picked) < 3 else None)
        _refresh()
        page.update()

    def _submit(_):
        cname = name_tf.value.strip()
        if len(cname) < 2:
            warn_box.visible, confirm_step["armed"] = True, False
            _refresh()
            page.update()
            return
        warn_box.visible = False
        if not confirm_step["armed"]:
            confirm_step["armed"] = True
            _refresh()
            page.update()
            return
        labels = _six_labels()
        chosen_names = [labels[i] for i in sorted(picked)]
        CW_STATE["custom_slang_proposal"] = {"name": cname, "votes": chosen_names}
        subj = quote(f"Spock-Word: Новый сленг «{cname}»")
        body = quote(f"Предложенный сленг: {cname}\nВыбор 3 из 6: {', '.join(chosen_names)}\nID паспорта: {CW_STATE.get('user_id', '')}")
        open_ext_url(page, f"mailto:{AUTHOR_CONTACTS['email']}?subject={subj}&body={body}")
        page.pop_dialog()
        _open_thanks_dialog(page, lang, mult, cname)

    name_tf.on_change = lambda _: (setattr(warn_box, "visible", False), _refresh(), page.update())
    send_btn.on_click = _submit
    _refresh()

    return ft.Container(
        padding=12, border_radius=12, bgcolor="#3B0764", border=ft.Border.all(1.5, ft.Colors.AMBER_400),
        content=ft.Column([
            ft.Text(tr(lang, "slang_hint"), size=int(11 * mult), color=ft.Colors.PURPLE_100),
            warn_box, name_tf, poll_hdr, tiles_col,
            ft.Row([send_btn, ft.OutlinedButton(content=ft.Text(tr(lang, "slang_back"), size=int(12 * mult), color=ft.Colors.WHITE), on_click=lambda _: on_cancel())], spacing=8),
        ], spacing=8),
    )
