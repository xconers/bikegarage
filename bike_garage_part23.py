# === Stage 23: Активность по дням недели ===
# Project: BikeGarage
import collections


def activity_map_by_weekday(activities):
    """Формирует текстовую карту активности по дням недели.

    activities - список кортежей (день_недели, количество_действий).
    Возвращает строку с группировкой по дням в порядке недели.
    """
    weekday_order = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]
    counts = collections.Counter()
    for day, count in activities:
        counts[day] += count

    lines = []
    lines.append("Карта активности по дням недели:")
    for name in weekday_order:
        total = counts.get(name, 0)
        if total:
            bar = "#" * total
        else:
            bar = "-" * 3
        lines.append(f"{name}: {bar} ({total})")
    return "\n".join(lines)
