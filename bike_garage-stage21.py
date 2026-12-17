# === Stage 21: Ключевые метрики ===
# Project: BikeGarage
from datetime import date


def _parse_date(value):
    if isinstance(value, date):
        return value
    if isinstance(value, str):
        try:
            return date.fromisoformat(value.strip())
        except ValueError:
            return None
    return None


class BikeMetrics:

    def __init__(self, bikes):
        self.bikes = bikes

    def total_bikes(self):
        return len(self.bikes)

    def total_mileage(self):
        return sum(bike.mileage for bike in self.bikes)

    def average_mileage(self):
        count = self.total_bikes()
        if count == 0:
            return 0
        return self.total_mileage() / count

    def max_mileage(self):
        return max((bike.mileage for bike in self.bikes), default=0)

    def min_mileage(self):
        return min((bike.mileage for bike in self.bikes), default=0)

    def latest_service(self):
        serviced = [bike for bike in self.bikes if bike.last_service is not None]
        if not serviced:
            return None
        return max(serviced, key=lambda bike: bike.last_service).last_service

    def unserviced_count(self):
        return sum(1 for bike in self.bikes if bike.last_service is None)

    def average_mileage_by_type(self):
        grouped = {}
        for bike in self.bikes:
            grouped.setdefault(bike.type, []).append(bike.mileage)
        return {bike_type: sum(values) / len(values) for bike_type, values in grouped.items()}


def format_report(metrics):
    lines = []
    lines.append("Отчёт по гаражу велосипедов")
    lines.append("=" * 40)
    lines.append(f"Всего велосипедов: {metrics.total_bikes()}")
    lines.append(f"Общий пробег: {metrics.total_mileage()} км")
    lines.append(f"Средний пробег: {metrics.average_mileage():.1f} км")
    lines.append(f"Максимальный пробег: {metrics.max_mileage()} км")
    lines.append(f"Минимальный пробег: {metrics.min_mileage()} км")
    lines.append(f"Последнее обслуживание: {metrics.latest_service().isoformat() if metrics.latest_service() else 'нет'}")
    lines.append(f"Без обслуживания: {metrics.unserviced_count()}")
    by_type = metrics.average_mileage_by_type()
    lines.append("Средний пробег по типам:")
    for bike_type, value in sorted(by_type.items()):
        lines.append(f"  - {bike_type}: {value:.1f} км")
    return "\n".join(lines)


def print_report(metrics):
    print(format_report(metrics))
