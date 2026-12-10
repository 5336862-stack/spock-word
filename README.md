# 🧩 Спок-Ворд v1.5 (Семейство Оазис / Co-Perpetuum)

> **Портал семейства:** `https://coperpetuum.ru` (мобильное зеркало: `https://coperp.ru`)  
> **Точка входа:** `run_crossword.py`  
> **Утилиты:** `apply.py`, `tools_pack_writer.py`, `tools_sync_web_packs.py`, `tools_test_oasis_sync.py`

---

## 🎯 Итоги релиза v1.5
Полноценная мультиязычная игра экосистемы **Оазис (Co-Perpetuum)** с единым кошельком МФО и 6-словным ключом восстановления с **МузБоксом** (`spock_core`):

1. **Три игровых режима:**
   - **🧩 Определение (Классический):** ИИ предлагает слово по определению в выбранном сленге (*Деловой, Насмешливый, Молодёжный, Романтический*). Свайпы: `Вправо` (верно), `Влево` (поймать ошибку ИИ), `Вверх/Вниз` (ручная правка букв за `-1`).
   - **🔄 Наизнанку:** дано слово и два определения (истинное и выдумка ИИ) — выбор верного.
   - **✍️ Орфография (Спок-опрос):** сетка из 10 слов (5 правильных + 5 с опечатками) — выбор 5 верных слов с оценкой грамотности и вердиктом в стиле пресета.
2. **Мультиязычная база (`Spock-Pack v2`):** 360 терминов (`120 × 3 языка: RU / EN / IT`) по 6 темам (`science`, `economy`, `sport`, `culture`, `politics`, `cinema`) с едиными `id` и компактным построчным форматом JSON.
3. **Единый Паспорт Спок-Семейства (`lk_dialog.py`):** синхронизация с общей БД `music_box/spock_cabinet.db`, отображение общего баланса МФО, системное копирование 6-словного ключа и перенос кошелька между устройствами.
4. **Управляемый рекламный слот (`ad_banner.py` + `pack_loader.py`):** ротация баннеров Оазиса со ссылками на `coperpetuum.ru`, живая подкачка манифеста `manifest.json` и выкуп рекламы на 24 часа за `3 МФО`.
5. **Веб-витрина Оазиса (`docs/`):** портал на GitHub Pages (`https://coperpetuum.ru` + зеркало `coperp-mirror` для `coperp.ru`) с карточками проектов и «Симулятором Дисциплины (Calculus)» на `RU / EN / IT`.

---

## 🏗️ Архитектура (лимит ≤ 150 строк на файл)
- `crossword_engine/` — чистое ядро без UI (`blind_logic.py`, `ortho_poll.py`, `pack_loader.py`, `spont_repo.py`, `sound_fx.py`).
- `ui_crossword/` — интерфейс и локализация (`view_game.py`, `board_modes.py`, `ortho_board.py`, `ad_banner.py`, `lk_dialog.py`, `settings_dialog.py`, `state.py`, `widgets_cw.py`, `i18n_cw.py`, `i18n_ortho.py`).
- `docs/` — статическая витрина и веб-пакеты (`index.html`, `app.js`, `CNAME`, `spock/manifest.json`, `spock/packs/*.json`).
- `run_crossword.py` — сборка зависимостей и запуск приложения.

## 📂 Актуальная структура
<!-- STRUCTURE_START -->
```text
📁 _Crossword/
├── .flet/
│   ├── storage/
│   │   ├── cache/
│   │   ├── data/
│   │   └── temp/
│   │       ├── tmpumu2w5fn/
│   │       │   ├── index.html
│   │       │   └── manifest.json
│   │       └── tmpxg5seixr/
│   │           ├── 09e0bdd76cc37c45a7a424927d1f08cdc08e22e764bf2d032d29640d75efaff8.gz
│   │           ├── 31712c9c356be6799710f070ed75bc3e69d0549988e6dfd0df9dab158476a61f.gz
│   │           ├── 8ace5c0b78034f87af21fd38892d7f0edb7ee8e2bc3eb4ac7d2ccb87a8134a86.gz
│   │           ├── b8ea8d8e1ac23e92e4a01c1bf94ed12f817441926297083db534fb7b35b06eec.gz
│   │           ├── c96b1c41671dcea46e69b1248c19fa077c686f82779065566e06924d0ad3361f.gz
│   │           ├── da363628ef14a58c66a9ead77c0df39354072158be107b7ff43890c57633e9da.gz
│   │           └── f372080cd7d33bd0e61ddb0035d8f7cf74699e2475c9bd6ff4743893d3e46671.gz
│   ├── .gitignore
│   └── README.md
├── .github/
│   └── workflows/
│       └── build.yml
├── _Chat_Vault/
│   └── 2026-12-10_0121_разобрал_вашу_«кашу»_атомарных_заметок_объединил.md
├── crossword_engine/
│   ├── blind_logic.py
│   ├── ortho_poll.py
│   ├── pack_loader.py
│   ├── prefs_store.py
│   ├── sound_fx.py
│   └── spont_repo.py
├── docs/
│   ├── spock/
│   │   ├── packs/
│   │   │   ├── cinema_v2_en.json
│   │   │   ├── cinema_v2_it.json
│   │   │   ├── cinema_v2_ru.json
│   │   │   ├── culture_v2_en.json
│   │   │   ├── culture_v2_it.json
│   │   │   ├── culture_v2_ru.json
│   │   │   ├── economy_v2_en.json
│   │   │   ├── economy_v2_it.json
│   │   │   ├── economy_v2_ru.json
│   │   │   ├── politics_v2_en.json
│   │   │   ├── politics_v2_it.json
│   │   │   ├── politics_v2_ru.json
│   │   │   ├── science_v2_en.json
│   │   │   ├── science_v2_it.json
│   │   │   ├── science_v2_ru.json
│   │   │   ├── sport_v2_en.json
│   │   │   ├── sport_v2_it.json
│   │   │   └── sport_v2_ru.json
│   │   └── manifest.json
│   ├── app.js
│   ├── CNAME
│   ├── i18n_landing.json
│   └── index.html
├── packs/
│   ├── .ads_cache.json
│   ├── .user_prefs.json
│   ├── cinema_v2_en.json
│   ├── cinema_v2_it.json
│   ├── cinema_v2_ru.json
│   ├── culture_v2_en.json
│   ├── culture_v2_it.json
│   ├── culture_v2_ru.json
│   ├── economy_v2_en.json
│   ├── economy_v2_it.json
│   ├── economy_v2_ru.json
│   ├── politics_v2_en.json
│   ├── politics_v2_it.json
│   ├── politics_v2_ru.json
│   ├── science_v2_en.json
│   ├── science_v2_it.json
│   ├── science_v2_ru.json
│   ├── sport_v2_en.json
│   ├── sport_v2_it.json
│   └── sport_v2_ru.json
├── ui_crossword/
│   ├── ad_banner.py
│   ├── author_dialog.py
│   ├── board_modes.py
│   ├── i18n_cw.py
│   ├── i18n_ortho.py
│   ├── i18n_share.py
│   ├── lang_picker.py
│   ├── lk_dialog.py
│   ├── ortho_board.py
│   ├── settings_dialog.py
│   ├── settings_parts.py
│   ├── share_dialog.py
│   ├── slang_vote.py
│   ├── state.py
│   ├── view_game.py
│   └── widgets_cw.py
├── .gitignore
├── apply.py
├── CHANGELOG.md
├── decorators.py
├── pyproject.toml
├── README.md
├── requirements.txt
├── run_crossword.py
├── tools_pack_writer.py
├── tools_sync_web_packs.py
├── tools_test_oasis_sync.py
└── VERSION
```
*Зафиксировано SwissTools: 2026-12-10 01:21 | Версия: v1.5.0*
<!-- STRUCTURE_END -->
