"""
Модуль: crossword_engine/spont_repo.py
Назначение: База понятий (Спонт) для «Спок-ворд» на 3 языках, 4 стилях сленга и с ложными определениями.
"""
from typing import List, Dict

SLANG_STYLES = {
    "business": {"ru": "Деловой", "en": "Business", "it": "Formale"},
    "mocking": {"ru": "Насмешливый", "en": "Mocking", "it": "Ironico"},
    "youth": {"ru": "Молодёжный", "en": "Youth", "it": "Giovanile"},
    "romantic": {"ru": "Романтический", "en": "Romantic", "it": "Romantico"},
}

SPONT_ITEMS: List[Dict] = [
    {
        "id": "sw_01",
        "dir": {"ru": "6 букв • Экономика", "en": "6 letters • Economy", "it": "6 lettere • Economia"},
        "word": {"ru": "ДЕФОЛТ", "en": "DEFAULT", "it": "DEFAULT"},
        "ai_guess": {"ru": "ДЕФЛОТ", "en": "DEFAUTL", "it": "DEFAUTL"},
        "fake_clue": {"ru": "Внезапный роспуск военно-морского флота в мирное время.", "en": "Sudden disbandment of the navy in peacetime.", "it": "Scioglimento improvviso della flotta."},
        "clues": {
            "business": {"ru": "Невыполнение обязательств по возврату долга.", "en": "Failure to fulfill debt obligations.", "it": "Mancato adempimento degli obblighi."},
            "mocking": {"ru": "Внезапный отказ платить по счетам с умным видом.", "en": "Sudden refusal to pay bills with a smart face.", "it": "Rifiuto improvviso di pagare i conti."},
            "youth": {"ru": "Полный кринж в экономике, когда бабки обнулились.", "en": "Total economic cringe when cash hits zero.", "it": "Cringe totale quando i soldi vanno a zero."},
            "romantic": {"ru": "Банкротство разбитого сердца, не способного любить.", "en": "Bankruptcy of a broken heart unable to love.", "it": "Bancarotta di un cuore spezzato."},
        },
    },
    {
        "id": "sw_02",
        "dir": {"ru": "6 букв • Спорт", "en": "8 letters • Sport", "it": "8 lettere • Sport"},
        "word": {"ru": "НОКАУТ", "en": "KNOCKOUT", "it": "KNOCKOUT"},
        "ai_guess": {"ru": "НОКАУТ", "en": "KNOCKOUT", "it": "KNOCKOUT"},
        "fake_clue": {"ru": "Тайный сговор судей до начала финального раунда.", "en": "Secret collusion of judges before the final round.", "it": "Accordo segreto dei giudici prima della finale."},
        "clues": {
            "business": {"ru": "Досрочное завершение поединка по правилам бокса.", "en": "Early termination of a boxing match.", "it": "Conclusione anticipata di un incontro."},
            "mocking": {"ru": "Мгновенный крепкий сон на ринге вопреки прогнозам.", "en": "Instant deep sleep in the ring despite forecasts.", "it": "Sonno profondo istantaneo sul ring."},
            "youth": {"ru": "Жесткий ваншот, после которого тушат свет.", "en": "Hard one-shot that turns the lights off.", "it": "Colpo secco che spegne le luci."},
            "romantic": {"ru": "Удар судьбы от первого взгляда в твои глаза.", "en": "A blow of fate from the first look into your eyes.", "it": "Colpo del destino al primo sguardo."},
        },
    },
    {
        "id": "sw_03",
        "dir": {"ru": "9 букв • Геометрия", "en": "8 letters • Geometry", "it": "9 lettere • Geometria"},
        "word": {"ru": "СИММЕТРИЯ", "en": "SYMMETRY", "it": "SIMMETRIA"},
        "ai_guess": {"ru": "СИМЕТРИЯ", "en": "SYMETRY", "it": "SIMETRIA"},
        "fake_clue": {"ru": "Прибор для измерения глубины океанских впадин.", "en": "Device for measuring the depth of ocean trenches.", "it": "Strumento per misurare la profondità degli oceani."},
        "clues": {
            "business": {"ru": "Соразмерность и пропорциональность частей целого.", "en": "Proportionality of parts of a whole.", "it": "Proporzionalità delle parti di un insieme."},
            "mocking": {"ru": "Когда левая и правая стрелки на глазах совпали.", "en": "When left and right eyeliners finally match.", "it": "Quando l'eyeliner destro e sinistro coincidono."},
            "youth": {"ru": "Четкий зеркальный визуал для перфекционистов.", "en": "Crisp mirror visual for perfectionists.", "it": "Visuale a specchio perfetto."},
            "romantic": {"ru": "Безупречное отражение твоей души в моей.", "en": "Flawless reflection of your soul in mine.", "it": "Riflesso impeccabile della tua anima nella mia."},
        },
    },
    {
        "id": "sw_04",
        "dir": {"ru": "8 букв • Физика", "en": "9 letters • Physics", "it": "9 lettere • Fisica"},
        "word": {"ru": "РЕЗОНАНС", "en": "RESONANCE", "it": "RISONANZA"},
        "ai_guess": {"ru": "РЕЗОНАНЦ", "en": "RESONANSE", "it": "RISONANSA"},
        "fake_clue": {"ru": "Полное затухание звука в безвоздушном пространстве.", "en": "Complete attenuation of sound in a vacuum.", "it": "Attenuazione totale del suono nel vuoto."},
        "clues": {
            "business": {"ru": "Резкое возрастание амплитуды вынужденных колебаний.", "en": "Sharp increase in the amplitude of oscillations.", "it": "Aumento brusco dell'ampiezza delle oscillazioni."},
            "mocking": {"ru": "Физическое оправдание для орущих за стеной соседей.", "en": "Physical excuse for neighbors screaming behind the wall.", "it": "Scusa fisica per i vicini che urlano."},
            "youth": {"ru": "Дикий вайб, когда всех штырит в унисон.", "en": "Wild vibe when everyone catches the same wave.", "it": "Vibe pazzesco quando tutti vibrano all'unisono."},
            "romantic": {"ru": "Когда два сердца бьются на одной тайной частоте.", "en": "When two hearts beat on the same secret frequency.", "it": "Quando due cuori battono sulla stessa frequenza."},
        },
    },
]


def get_round_cards(lang: str = "ru", style: str = "mocking", count: int = 4) -> List[Dict]:
    lang = lang if lang in ("ru", "en", "it") else "ru"
    style = style if style in SLANG_STYLES else "mocking"
    return [
        {
            "id": it["id"],
            "dir": it["dir"][lang],
            "word": it["word"][lang],
            "ai_guess": it["ai_guess"][lang],
            "clue": it["clues"][style][lang],
            "fake_clue": it["fake_clue"][lang],
        }
        for it in SPONT_ITEMS[:count]
    ]
