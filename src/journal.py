"""Чтение и очистка журнала команд."""
import csv

from src.dialog import handle_text

FIELDS = {"id", "command", "ms"}


def parse_row(row, used_ids):
    """Возвращает (id, команда, мс) или None для плохой строки."""
    command = (row["command"] or "").strip()
    try:
        number, ms = int(row["id"]), int(row["ms"])
    except (TypeError, ValueError):
        return None
    if number <= 0 or number in used_ids or not command or ms < 0:
        return None
    return number, command, ms


def read_journal(path):
    """Возвращает список (намерение, мс) и число пропущенных строк."""
    records, used_ids, rejected = [], set(), 0
    with open(path, encoding="utf-8-sig", newline="") as source:
        reader = csv.DictReader(source)
        if not FIELDS <= set(reader.fieldnames or []):
            raise ValueError("Нужны столбцы id, command и ms")
        for row in reader:
            parsed = parse_row(row, used_ids)
            if parsed is None:
                rejected += 1
                continue
            number, command, ms = parsed
            used_ids.add(number)
            records.append((handle_text(command)["intent"], ms))
    if not records:
        raise ValueError("Нет корректных записей")
    return records, rejected
