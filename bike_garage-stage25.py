# === Stage 25: Сохранение в файл ===
# Project: BikeGarage
import json
import os
import tempfile

class StorageError(Exception):
    pass


class BikeGarageStorage:
    def __init__(self, filepath):
        self.filepath = filepath
        self.bikes = {}
        self.load()

    def load(self):
        if not os.path.exists(self.filepath):
            return
        try:
            with open(self.filepath, "r", encoding="utf-8") as f:
                data = json.load(f)
        except (json.JSONDecodeError, OSError):
            raise StorageError("Не удалось прочитать файл сохранения: {}".format(self.filepath))
        self.bikes = data.get("bikes", {})

    def save(self):
        data = {"bikes": self.bikes}
        directory = os.path.dirname(os.path.abspath(self.filepath))
        fd, tmp_path = tempfile.mkstemp(dir=directory, prefix=".bikegarage_", suffix=".tmp")
        try:
            with os.fdopen(fd, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
                f.flush()
                os.fsync(f.fileno())
            os.replace(tmp_path, self.filepath)
        except OSError:
            if os.path.exists(tmp_path):
                os.remove(tmp_path)
            raise
        except BaseException:
            if os.path.exists(tmp_path):
                os.remove(tmp_path)
            raise

    def add_bike(self, bike):
        self.bikes[bike.name] = {
            "name": bike.name,
            "type": bike.type,
            "mileage": bike.mileage,
            "last_service": bike.last_service,
        }
        self.save()

    def update_mileage(self, bike):
        self.bikes[bike.name]["mileage"] = bike.mileage
        self.save()

    def add_service(self, bike):
        self.bikes[bike.name]["last_service"] = bike.last_service
        self.save()

    def get_state(self):
        return self.bikes
