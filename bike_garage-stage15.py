# === Stage 15: История изменений ===
# Project: BikeGarage
class ServiceRecord:
    def __init__(self, date, description):
        self.date = date
        self.description = description


class Bicycle:
    def __init__(self, name, type):
        self.name = name
        self.type = type
        self.mileage = 0.0
        self.service_date = None
        self.change_history = []

    def add_change(self, description):
        record = ServiceRecord(self._now(), description)
        self.change_history.append(record)

    def _now(self):
        import datetime
        return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def get_change_history(self):
        return list(self.change_history)
