"""
Модуль: ui_crossword/i18n_ortho.py
Назначение: Локализация «Спок-опроса», витрины и ЛК на RU / EN / IT.
"""
from ui_crossword.i18n_share import SHARE_STRINGS

ORTHO_STRINGS = {
    "ru": {
        "oasis_pack": "ПАКЕТЫ", "ad_partner": "РЕКЛАМА",
        "promo_mb": "МузБокс: удвой свои МФО по единому ключу!",
        "promo_lang": "360 карточек на RU / EN / IT — тренируй языки в Оазисе!",
        "promo_partner": "Витрина Оазис: полезные сервисы и партнёры проекта.",
        "ad_mute_tip": "Скрыть баннер на 24 часа за 3 МФО",
        "lk_copy": "Скопировать ключ", "lk_copied": "✅ Ключ скопирован в буфер обмена!",
        "lk_toggle_restore": "🔄 Перенести кошелёк с другого устройства",
        "lk_restore_lbl": "Вставьте 6 слов ключа через дефис",
        "lk_restore_btn": "Загрузить баланс по ключу", "lk_restored": "✅ Паспорт и баланс МФО синхронизированы!",
        "lk_bad_seed": "Нужно ровно 6 слов через дефис",
        "ortho_picked": "Выбрано: {cur}/{req}", "ortho_task": "Отметь {req} слов без ошибок",
        "ortho_check": "Проверить грамотность", "ortho_res": "Грамотность: {pct}% ({hits}/{total})",
        "ortho_v_mocking_high": "Словарь Ожегова нервно курит в сторонке!", "ortho_v_mocking_mid": "Почти интеллигенция, но пара опечаток проскочила.",
        "ortho_v_mocking_low": "Твой внутренний корректор сегодня взял отгул!", "ortho_v_youth_high": "Краш орфографии! Максимальный скилл без багов.",
        "ortho_v_youth_mid": "Норм вайб, но автозамена тебя всё ещё страхует.", "ortho_v_youth_low": "Срочно нужен патч для словаря, бро!",
        "ortho_v_business_high": "Безупречный уровень деловой грамотности.", "ortho_v_business_mid": "Удовлетворительный результат, требуется вычитка.",
        "ortho_v_business_low": "Критическое число ошибок, рекомендована проверка.", "ortho_v_romantic_high": "Твои слова звучат как чистая поэзия без единой помарки.",
        "ortho_v_romantic_mid": "Милые опечатки только добавляют тебе шарма.", "ortho_v_romantic_low": "От любви кружится голова, и буквы путаются в танце.",
    },
    "en": {
        "oasis_pack": "PACKS", "ad_partner": "SPONSOR",
        "promo_mb": "MusicBox: double your MFI with one recovery key!",
        "promo_lang": "360 cards in RU / EN / IT — train languages in Oasis!",
        "promo_partner": "Oasis Showcase: useful tools & family partners.",
        "ad_mute_tip": "Hide banner for 24h for 3 MFI",
        "lk_copy": "Copy key", "lk_copied": "✅ Key copied to clipboard!",
        "lk_toggle_restore": "🔄 Restore wallet from another device",
        "lk_restore_lbl": "Paste 6 hyphenated key words",
        "lk_restore_btn": "Load balance by key", "lk_restored": "✅ Passport and MFI balance synced!",
        "lk_bad_seed": "Enter exactly 6 hyphenated words",
        "ortho_picked": "Picked: {cur}/{req}", "ortho_task": "Pick {req} correctly spelled words",
        "ortho_check": "Check Spelling", "ortho_res": "Literacy: {pct}% ({hits}/{total})",
        "ortho_v_mocking_high": "Oxford Dictionary is taking notes from you!", "ortho_v_mocking_mid": "Almost a scholar, though a couple typos slipped by.",
        "ortho_v_mocking_low": "Your inner spellchecker clearly took the day off!", "ortho_v_youth_high": "Spelling legend! Zero bugs, pure grammar flex.",
        "ortho_v_youth_mid": "Solid vibe, though autocorrect still saves your life.", "ortho_v_youth_low": "Your vocabulary urgently needs a hotfix, bro!",
        "ortho_v_business_high": "Impeccable executive literacy standard.", "ortho_v_business_mid": "Satisfactory result; final proofreading advised.",
        "ortho_v_business_low": "High error rate; editorial review recommended.", "ortho_v_romantic_high": "Your words flow like pure poetry without a single flaw.",
        "ortho_v_romantic_mid": "Sweet little typos only add to your charm.", "ortho_v_romantic_low": "Love makes your head spin and letters dance around.",
    },
    "it": {
        "oasis_pack": "PACCHETTI", "ad_partner": "PARTNER",
        "promo_mb": "MusicBox: raddoppia i tuoi MFI con una chiave unica!",
        "promo_lang": "360 carte in RU / EN / IT — allena le lingue in Oasi!",
        "promo_partner": "Vetrina Oasi: servizi utili e partner del progetto.",
        "ad_mute_tip": "Nascondi banner per 24 ore a 3 MFI",
        "lk_copy": "Copia chiave", "lk_copied": "✅ Chiave copiata negli appunti!",
        "lk_toggle_restore": "🔄 Trasferisci portafoglio da altro dispositivo",
        "lk_restore_lbl": "Incolla le 6 parole della chiave",
        "lk_restore_btn": "Carica saldo con chiave", "lk_restored": "✅ Passaporto e saldo MFI sincronizzati!",
        "lk_bad_seed": "Inserisci esattamente 6 parole con trattino",
        "ortho_picked": "Scelte: {cur}/{req}", "ortho_task": "Segna {req} parole scritte bene",
        "ortho_check": "Verifica ortografia", "ortho_res": "Ortografia: {pct}% ({hits}/{total})",
        "ortho_v_mocking_high": "L'Accademia della Crusca prende appunti da te!", "ortho_v_mocking_mid": "Quasi perfetto, ma qualche doppia ti è sfuggita.",
        "ortho_v_mocking_low": "Il tuo correttore automatico oggi ha preso ferie!", "ortho_v_youth_high": "Leggenda assoluta! Zero bug e grammatica top.",
        "ortho_v_youth_mid": "Buon livello, ma il T9 ti salva ancora la vita.", "ortho_v_youth_low": "Serve subito una patch per il vocabolario, bro!",
        "ortho_v_business_high": "Livello impeccabile di ortografia formale.", "ortho_v_business_mid": "Risultato discreto, consigliata una rilettura.",
        "ortho_v_business_low": "Troppi errori rilevati, necessaria revisione.", "ortho_v_romantic_high": "Le tue parole scorrono come pura poesia senza macchia.",
        "ortho_v_romantic_mid": "I piccoli errori aggiugono solo un pizzico di fascino.", "ortho_v_romantic_low": "L'amore fa girare la testa e le lettere danzano.",
    },
}

for _l, _s in SHARE_STRINGS.items():
    ORTHO_STRINGS.setdefault(_l, {}).update(_s)
