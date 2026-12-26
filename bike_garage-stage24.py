# === Stage 24: Что требует внимания ===
# Project: BikeGarage
from datetime import date


def find_overdue_maintenance(bike):
    """Возвращает список обслуживаний, срок которых уже наступил."""
    if not bike.get("maintenance"):
        return []
    today = date.today()
    overdue = []
    for record in bike["maintenance"]:
        service_date = record.get("date")
        next_service = record.get("next_service")
        if next_service:
            try:
                deadline = date.fromisoformat(next_service)
                if deadline <= today:
                    overdue.append(record)
            except (ValueError, TypeError):
                continue
    return overdue


def find_stuck_bikes(bike):
    """Возвращает велосипеды, у которых нет ни одной записи обслуживания."""
    if not bike.get("maintenance"):
        return [bike]
    return [bike] if not bike["maintenance"] else []


def find_incomplete_records(bike):
    """Возвращает записи обслуживания с недостающими полями."""
    incomplete = []
    required_fields = ("date", "next_service")
    for record in bike.get("maintenance", []):
        if not isinstance(record, dict):
            continue
        missing = [field for field in required_fields if not record.get(field)]
        if missing:
            incomplete.append({"record": record, "missing": missing})
    return incomplete


def build_attention_summary(bike):
    """Собирает сводку: что требует внимания по трём категориям."""
    overdue = find_overdue_maintenance(bike)
    stuck_bikes = find_stuck_bikes(bike)
    incomplete = find_incomplete_records(bike)

    summary = {
        "overdue_maintenance": overdue,
        "stuck_bikes": stuck_bikes,
        "incomplete_records": incomplete,
    }
    return summary


def format_attention_summary(summary):
    """Формирует читаемый текстовый отчёт из сводки."""
    lines = []

    overdue = summary.get("overdue_maintenance", [])
    if overdue:
        lines.append("Просроченные работы:")
        for record in overdue:
            bike_name = record.get("bike", {}).get("name", "без названия")
            lines.append(f"  - {bike_name}: срок {record.get('next_service')}")
    else:
        lines.append("Просроченные работы: нет")

    stuck = summary.get("stuck_bikes", [])
    if stuck:
        lines.append("Велосипеды без обслуживания:")
        for bike in stuck:
            lines.append(f"  - {bike.get('name', 'без названия')}")
    else:
        lines.append("Велосипеды без обслуживания: нет")

    incomplete = summary.get("incomplete_records", [])
    if incomplete:
        lines.append("Неполные записи:")
        for item in incomplete:
            bike_name = item["record"].get("bike", {}).get("name", "без названия")
            fields = ", ".join(item["missing"])
            lines.append(f"  - {bike_name}: не хватает {fields}")
    else:
        lines.append("Неполные записи: нет")

    return "\n".join(lines)
