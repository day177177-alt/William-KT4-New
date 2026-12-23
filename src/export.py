"""Текстовый отчёт и диаграммы SVG без сторонних библиотек."""
from html import escape


def draw_chart(target, heading, data):
    """Рисует вертикальную столбчатую диаграмму."""
    peak = max(data.values()) or 1
    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 420">',
        '<rect width="600" height="420" fill="#f6f3ec"/>',
        '<g font-family="Arial" font-size="18" fill="#0f3d3e" '
        'text-anchor="middle">',
        f'<text x="300" y="36" font-size="22">{escape(heading)}</text>',
    ]
    for position, (label, value) in enumerate(data.items()):
        left = 60 + position * 180
        height = 280 * value / peak
        top = 360 - height
        parts += [
            f'<rect x="{left}" y="{top}" width="120" height="{height}" '
            'fill="#e07a3f"/>',
            f'<text x="{left + 60}" y="{top - 8}">{value:.2f}</text>',
            f'<text x="{left + 60}" y="390">{escape(label)}</text>',
        ]
    parts.append("</g></svg>")
    target.write_text("\n".join(parts), encoding="utf-8")


def write_results(folder, overall, groups, rejected):
    """Создаёт report.txt, count.svg, time.svg и возвращает текст."""
    folder.mkdir(parents=True, exist_ok=True)
    counts = {name: item["count"] for name, item in groups.items()}
    means = {name: item["mean"] for name, item in groups.items()}
    draw_chart(folder / "count.svg", "Число команд, шт.", counts)
    draw_chart(folder / "time.svg", "Среднее время ответа, мс", means)
    slowest = max(means, key=means.get)
    lines = [
        "William: анализ журнала команд",
        f"Принято записей: {overall['count']}. Пропущено: {rejected}.",
        f"Среднее время: {overall['mean']:.2f} мс.",
        f"Минимум: {overall['minimum']} мс. "
        f"Максимум: {overall['maximum']} мс.",
    ]
    for name, item in groups.items():
        average = item["mean"]
        lines.append(f"{name}: {item['count']} шт., {average:.2f} мс.")
    lines.append(f"Дольше всего в среднем: «{slowest}» "
                 f"({means[slowest]:.2f} мс).")
    text = "\n".join(lines)
    (folder / "report.txt").write_text(text + "\n", encoding="utf-8")
    return text
