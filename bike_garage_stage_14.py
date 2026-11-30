# === Stage 14: Смена статуса ===
# Project: BikeGarage
from datetime import date


class BikeStatusTransitionError(Exception):
    pass


class Bike:
    def __init__(self, name, bike_type):
        self.name = name
        self.bike_type = bike_type
        self.odometer = 0
        self.last_service_date = None
        self.status = "operational"

    def set_status(self, new_status, reason):
        allowed_transitions = {
            "operational": {"maintenance", "retired"},
            "maintenance": {"operational", "retired"},
            "retired": set(),
        }
        if new_status not in allowed_transitions.get(self.status, set()):
            raise BikeStatusTransitionError(
                f"Недопустимый переход статуса: {self.status} -> {new_status}"
            )
        if not reason or not reason.strip():
            raise ValueError("Причина смены статуса обязательна")
        self.status = new_status
        self.last_service_date = date.today() if new_status == "maintenance" else self.last_service_date
