# === Stage 17: Месячный отчёт ===
# Project: BikeGarage
import calendar
from datetime import datetime


def build_month_report(year: int, month: int, maintenance_events: list) -> dict:
    """Формирует месячный отчёт: суммарные показатели и сравнение с прошлым месяцем."""
    if not (1 <= month <= 12):
        raise ValueError("Месяц должен быть от 1 до 12")

    current_total = sum(
        event.get("mileage", 0) for event in maintenance_events
    )
    current_count = len(maintenance_events)

    prev_month = month - 1 if month > 1 else 12
    prev_year = year if month > 1 else year - 1
    prev_month_name = calendar.month_name[prev_month]
    current_month_name = calendar.month_name[month]

    prev_events = _load_previous_month(prev_year, prev_month)

    prev_total = sum(
        event.get("mileage", 0) for event in prev_events
    )
    prev_count = len(prev_events)

    mileage_growth = (
        (current_total - prev_total) / prev_total * 100
        if prev_total else 0.0
    )
    visits_growth = (
        (current_count - prev_count) / prev_count * 100
        if prev_count else 0.0
    )

    return {
        "period": f"{current_month_name} {year}",
        "total_mileage": current_total,
        "maintenance_visits": current_count,
        "previous_period": f"{prev_month_name} {prev_year}",
        "previous_mileage": prev_total,
        "previous_visits": prev_count,
        "mileage_growth_percent": round(mileage_growth, 2),
        "visits_growth_percent": round(visits_growth, 2),
    }


def _load_previous_month(year: int, month: int) -> list:
    """Имитирует подгрузку данных за прошлый месяц из хранилища."""
    storage_key = f"maintenance:{year}:{month}"
    try:
        cached = _get_cached(storage_key)
        if cached is not None:
            return cached
    except Exception:
        pass
    return []


def _get_cached(key: str):
    return None
