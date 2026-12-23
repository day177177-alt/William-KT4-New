"""Показатели времени ответа."""

TITLES = {"open": "Открытие", "stop": "Остановка", "question": "Вопрос"}


def describe(times):
    if not times:
        raise ValueError("Нет измерений")
    return {"count": len(times), "mean": sum(times) / len(times),
            "minimum": min(times), "maximum": max(times)}


def group_metrics(records):
    """Возвращает общие показатели и показатели по группам."""
    buckets = {}
    for intent, ms in records:
        buckets.setdefault(TITLES[intent], []).append(ms)
    overall = describe([ms for _, ms in records])
    return overall, {name: describe(t) for name, t in buckets.items()}
