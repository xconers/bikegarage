# === Stage 18: Износ цепи ===
# Project: BikeGarage
def estimate_chain_wear(odometer_km: float) -> float:
    """
    Оценка износа цепи по пробегу.

    Считаем, что новый велосипед проезжает примерно 10 000 км,
    прежде чем цепь потребует замены.

    Возвращаем долю износа в диапазоне [0.0, 1.0].
    """
    if odometer_km < 0:
        raise ValueError("Пробег не может быть отрицательным")

    threshold_km = 10_000.0
    wear = odometer_km / threshold_km
    return max(0.0, min(1.0, wear))


def estimate_cassette_wear(odometer_km: float) -> float:
    """
    Оценка износа кассеты по пробегу.

    Кассета изнашивается быстрее цепи, поэтому её срок службы
    принимается короче — примерно 5 000 км.

    Возвращаем долю износа в диапазоне [0.0, 1.0].
    """
    if odometer_km < 0:
        raise ValueError("Пробег не может быть отрицательным")

    threshold_km = 5_000.0
    wear = odometer_km / threshold_km
    return max(0.0, min(1.0, wear))


if __name__ == "__main__":
    bike_odometer = 8_000.0
    print("Износ цепи:", round(estimate_chain_wear(bike_odometer), 2))
    print("Износ кассеты:", round(estimate_cassette_wear(bike_odometer), 2))

    over_limit = 12_000.0
    print("Износ цепи (много):", round(estimate_chain_wear(over_limit), 2))
    print("Износ кассеты (много):", round(estimate_cassette_wear(over_limit), 2))
