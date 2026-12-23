"""Модуль диалога William. Автор: Абдуллаев Мухторджон."""

OPEN_PREFIX = "открой "
STOP_WORD = "стоп"


def handle_text(text: str) -> dict:
    """Определяет намерение по тексту голосовой команды."""
    phrase = text.strip().lower() if isinstance(text, str) else ""
    if not phrase:
        return {"intent": "error", "message": "Пустая команда"}
    if phrase == STOP_WORD:
        return {"intent": "stop"}
    if phrase.startswith(OPEN_PREFIX):
        target = phrase[len(OPEN_PREFIX):].strip()
        return {"intent": "open", "target": target}
    return {"intent": "question", "query": phrase}
