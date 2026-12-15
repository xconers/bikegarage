# === Stage 20: Календарная сетка ===
# Project: BikeGarage
def render_service_calendar(services, year, month):
    days_in_month = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    days_in_month.append(days_in_month[month] if month < 12 else 31)
    if month == 1:
        days_in_month[2] = 29
    first_weekday = _get_first_weekday(year, month)
    grid = _build_grid(year, month, days_in_month, first_weekday, services)
    _print_grid(grid)
    days_in_month.pop()


def _get_first_weekday(year, month):
    import calendar
    return calendar.day_name[calendar.day_name.index(calendar.weekday(year, month, 1))]


def _build_grid(year, month, days_in_month, first_weekday, services):
    grid = []
    for week in range(6):
        row = []
        for day in range(7):
            index = week * 7 + day
            if index < first_weekday or index >= first_weekday + days_in_month:
                row.append("")
                continue
            day_of_month = index - first_weekday + 1
            service = _find_service(year, month, day_of_month, services)
            row.append(f"{day_of_month:>2}  {service}" if service else f"{day_of_month:>2}")
        grid.append(row)
    return grid


def _find_service(year, month, day, services):
    for service in services:
        if service["year"] == year and service["month"] == month and service["day"] == day:
            return service["note"]
    return ""


def _print_grid(grid):
    header = "Понедельник    Вторник    Среда    Четверг    Пятница    Суббота    Воскресенье"
    print(header)
    print("-" * len(header))
    for row in grid:
        line = " | ".join(cell.ljust(12) if cell else " " * 12 for cell in row)
        print(line)
