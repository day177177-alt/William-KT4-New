# Голосовой помощник William

Учебный проект по дисциплине «Процессы разработки ПО».
Автор: Абдуллаев Мухторджон.

- КТ4: модуль `src/dialog.py`, функция `handle_text(text: str) -> dict`, тесты и CI.
- КТ5: анализ времени ответа по типам команд (отчёт и две диаграммы SVG).

## Запуск (Python 3.12)

    python main.py
    python main.py data/log.csv --out demo

Результаты лежат в `output/`: `report.txt`, `count.svg`, `time.svg`.
CSV содержит столбцы `id,command,ms`. Повторные и неверные строки пропускаются.
Времена в `data/log.csv` заданы вручную: это пример, а не замер устройства.

## Проверки

    pip install -r requirements.txt
    flake8 src tests main.py
    python -m pytest
