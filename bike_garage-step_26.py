# === Stage 26: Ротация резервных копий ===
# Project: BikeGarage
import os
import shutil
from datetime import datetime


def rotate_backups(directory, keep_count):
    """Оставить в директории только последние keep_count файлов-резервных копий."""
    if keep_count is None or keep_count <= 0:
        return
    if not os.path.isdir(directory):
        return

    backups = []
    for filename in os.listdir(directory):
        if filename.startswith("backup_"):
            full_path = os.path.join(directory, filename)
            if os.path.isfile(full_path):
                backups.append(full_path)

    backups.sort(key=lambda path: os.path.getmtime(path), reverse=True)

    for old_path in backups[keep_count:]:
        os.remove(old_path)


def create_backup(source_path, backup_dir, keep_count):
    """Создать резервную копию файла данных и применить ротацию."""
    if not os.path.isfile(source_path):
        raise FileNotFoundError(source_path)

    os.makedirs(backup_dir, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_path = os.path.join(backup_dir, f"backup_{timestamp}_{os.path.basename(source_path)}")
    shutil.copy2(source_path, backup_path)

    rotate_backups(backup_dir, keep_count)
    return backup_path


def list_backups(backup_dir):
    """Вернуть список доступных резервных копий от новых к старым."""
    if not os.path.isdir(backup_dir):
        return []

    backups = []
    for filename in os.listdir(backup_dir):
        if filename.startswith("backup_"):
            full_path = os.path.join(backup_dir, filename)
            if os.path.isfile(full_path):
                backups.append(full_path)

    backups.sort(key=lambda path: os.path.getmtime(path), reverse=True)
    return backups
