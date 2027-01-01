# === Stage 27: Миграции схемы ===
# Project: BikeGarage
def v1_to_v2(migrations_store):
    """Миграция v1 -> v2: добавляем поле 'тип' к каждому велосипеду."""
    bikes = list(migrations_store.get("bikes", []))
    for bike in bikes:
        bike.setdefault("type", "hybrid")
    migrations_store["bikes"] = bikes


def v2_to_v3(migrations_store):
    """Миграция v2 -> v3: нормализуем 'service_date' в 'service_date' (ISO)."""
    bikes = list(migrations_store.get("bikes", []))
    for bike in bikes:
        raw = bike.get("service_date")
        if isinstance(raw, str) and len(raw) == 10:
            bike["service_date"] = raw + "T00:00:00"
    migrations_store["bikes"] = bikes


def v3_to_v4(migrations_store):
    """Миграция v3 -> v4: добавляем справочник доступных типов велосипедов."""
    schema = migrations_store.setdefault("schema", {})
    schema["allowed_types"] = ["hybrid", "mountain", "road", "electric"]
    return migrations_store


def v4_to_v5(migrations_store):
    """Миграция v4 -> v5: добавляем поле 'mileage_unit' к каждому велосипеду."""
    bikes = list(migrations_store.get("bikes", []))
    for bike in bikes:
        bike.setdefault("mileage_unit", "km")
    migrations_store["bikes"] = bikes


MIGRATIONS = [
    v1_to_v2,
    v2_to_v3,
    v3_to_v4,
    v4_to_v5,
]


def migrate_schema(migrations_store, target_version):
    """Применяет цепочку миграций до указанной версии схемы."""
    migrations_store.setdefault("version", 1)
    current_version = migrations_store.get("version")
    for migration in MIGRATIONS:
        if current_version >= target_version:
            break
        migration(migrations_store)
        migrations_store["version"] = current_version + 1
    return migrations_store


def run_all_migrations(migrations_store):
    """Применяет все доступные миграции подряд."""
    current_version = migrations_store.get("version", 1)
    for migration in MIGRATIONS:
        if current_version >= len(MIGRATIONS):
            break
        migration(migrations_store)
        migrations_store["version"] = current_version + 1
    return migrations_store


if __name__ == "__main__":
    sample_store = {
        "version": 1,
        "bikes": [
            {"name": "CityRacer", "mileage": 1200, "service_date": "20240115"},
            {"name": "TrailBlazer", "mileage": 3400, "service_date": "20231201"},
        ],
    }
    print(migrate_schema(sample_store, 4))
