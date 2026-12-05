'''
Модуль: decorators.py
Назначение: быть «меткой для VSCodium и парсера admin.py
'''
# Чтобы в модулях работал декоратор @register без лишних импортов, 
# ничего не делает при запуске — он нужен только как «метка» для VSCodium и парсера admin.py).

def register(name: str | None = None):
    return lambda fn: fn