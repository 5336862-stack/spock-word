"""
Модуль: tools_test_oasis_sync.py
Назначение: Диагностика единой базы данных МФО (spock_cabinet.db) между Спок-Вордом и МузБоксом.
"""
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
_CANDIDATES = [
    BASE_DIR.parent / "music_box",
    Path(r"D:\A_\A\_Obmen___\_MuzAvtomat\music_box"),
]
SHARED_CORE = next((p for p in _CANDIDATES if p.exists()), _CANDIDATES[0])

def run_oasis_diagnostic():
    print("=== ДИАГНОСТИКА СВЯЗКИ ОАЗИС (СПОК-ВОРД <-> МУЗБОКС) ===")
    print(f"1. Папка Спок-Ворда: {BASE_DIR}")
    print(f"2. Папка МузБокса: {SHARED_CORE} -> {'НАЙДЕНА' if SHARED_CORE.exists() else 'НЕ НАЙДЕНА'}")

    if SHARED_CORE.exists() and str(SHARED_CORE) not in sys.path:
        sys.path.insert(0, str(SHARED_CORE))

    try:
        from spock_core.cabinet_db import SpockCabinetDB
        from spock_core.sync_client import SyncClient
        from spock_core.identity_store import IdentityStore
    except ImportError as err:
        print(f"[!] Ядро spock_core не подключено ({err}). Работает автономный режим.")
        return

    db_path = SHARED_CORE / "spock_cabinet.db" if SHARED_CORE.exists() else BASE_DIR / "spock_cabinet.db"
    print(f"3. Активный файл БД кошелька: {db_path}")

    db = SpockCabinetDB(db_path=str(db_path))
    sync = SyncClient(db=db)
    store = IdentityStore(db=db, sync=sync)
    ident = store.get_or_create()

    total_mfo = round(float(ident["confirmed_balance"]) + float(ident["pending_mfo"]), 2)
    print(f"4. Единый UUID паспорта: {ident['user_uuid']}")
    print(f"5. Ключ восстановления (6 слов): {ident['recovery_seed']}")
    print(f"6. Баланс МФО: подтверждено={ident['confirmed_balance']}, в ожидании={ident['pending_mfo']} | ИТОГО={total_mfo}")
    print("=== ПРОВЕРКА ЗАВЕРШЕНА УСПЕШНО ===")

if __name__ == "__main__":
    run_oasis_diagnostic()
