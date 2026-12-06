# === Stage 16: Недельный отчёт ===
# Project: BikeGarage
def generate_weekly_report(cycles, services, week_start, week_end):
    """
    Формирует недельный отчёт по велосипедам и обслуживанию в виде
    текстовой таблицы. week_start/week_end — строки в формате 'YYYY-MM-DD'.
    """
    from datetime import datetime, timedelta

    start = datetime.strptime(week_start, "%Y-%m-%d")
    end = datetime.strptime(week_end, "%Y-%m-%d")

    def fmt_date(value):
        if value is None:
            return "-"
        return value.strftime("%d.%m.%Y")

    lines = []
    lines.append("ВНЕШНИЙ РАМКА")
    lines.append("Велосипед | Тип | Пробег (км) | Обслуживание")
    lines.append("-" * 60)
    for cycle in cycles:
        name = cycle.get("name", "-")
        bike_type = cycle.get("type", "-")
        mileage = cycle.get("mileage", 0) or 0
        last_service = fmt_date(cycle.get("last_service_date"))
        lines.append(f"{name} | {bike_type} | {mileage} | {last_service}")

    lines.append("")
    lines.append("ОБСЛУЖИВАНИЕ")
    lines.append("Дата | Велосипед | Тип работ")
    lines.append("-" * 60)
    for service in services:
        date = fmt_date(service.get("date"))
        bike_name = service.get("cycle_name", "-")
        work_type = service.get("work_type", "-")
        lines.append(f"{date} | {bike_name} | {work_type}")

    lines.append("")
    lines.append("СВЯЗЬ: велосипеды со свежим обслуживанием в этой неделе")
    for cycle in cycles:
        date = cycle.get("last_service_date")
        if date and datetime.strptime(date, "%Y-%m-%d") >= start and datetime.strptime(date, "%Y-%m-%d") <= end:
            lines.append(f"  - {cycle.get('name', '-')} ({cycle.get('type', '-')})")

    return "\n".join(lines)
