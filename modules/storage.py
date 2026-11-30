"""
Data storage and file handling utility module for LifeSync.
Handles JSON (structured storage), CSV (export/import), Text (logs/activity notes), and Binary (backup/restore).
"""

import os
import json
import csv
import shutil
from datetime import datetime

# Resolve base directories relative to the project root
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")
BACKUP_DIR = os.path.join(BASE_DIR, "backups")
LOGS_DIR = os.path.join(BASE_DIR, "logs")
REPORTS_DIR = os.path.join(BASE_DIR, "reports")

# Ensure required folders exist
for folder in [DATA_DIR, BACKUP_DIR, LOGS_DIR, REPORTS_DIR]:
    os.makedirs(folder, exist_ok=True)


class StorageManager:
    """Manages file storage operations across JSON, CSV, Text, and Binary files."""

    @staticmethod
    def get_data_filepath(filename: str) -> str:
        """Returns the absolute path for a data file inside the data directory."""
        return os.path.join(DATA_DIR, filename)

    @staticmethod
    def load_json(filename: str, default_data=None):
        """
        Loads data from a JSON file. If the file doesn't exist or is corrupted,
        returns default_data (or empty dict/list if default_data is None).
        """
        if default_data is None:
            default_data = {}
        path = StorageManager.get_data_filepath(filename)
        if not os.path.exists(path):
            StorageManager.save_json(filename, default_data)
            return default_data

        try:
            with open(path, "r", encoding="utf-8") as f:
                return json.load(f)
        except (json.JSONDecodeError, OSError) as e:
            StorageManager.log_activity(f"Error loading {filename}: {e}")
            return default_data

    @staticmethod
    def save_json(filename: str, data) -> bool:
        """Saves data to a JSON file with pretty formatting."""
        path = StorageManager.get_data_filepath(filename)
        try:
            with open(path, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=4)
            return True
        except OSError as e:
            StorageManager.log_activity(f"Error saving {filename}: {e}")
            return False

    @staticmethod
    def log_activity(message: str, log_filename: str = "activity_log.txt"):
        """
        Appends an activity or event to the text log file using append mode.
        Demonstrates text file handling (append mode).
        """
        log_path = os.path.join(LOGS_DIR, log_filename)
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        try:
            with open(log_path, "a", encoding="utf-8") as f:
                f.write(f"[{timestamp}] {message}\n")
        except OSError:
            pass

    @staticmethod
    def read_activity_log(log_filename: str = "activity_log.txt", max_lines: int = 50) -> list:
        """
        Demonstrates reading text files using readlines().
        Returns the last `max_lines` from the log.
        """
        log_path = os.path.join(LOGS_DIR, log_filename)
        if not os.path.exists(log_path):
            return []
        try:
            with open(log_path, "r", encoding="utf-8") as f:
                lines = f.readlines()
                return lines[-max_lines:]
        except OSError:
            return []

    @staticmethod
    def export_csv(filename: str, headers: list, rows: list) -> str:
        """
        Exports a list of row dictionaries or lists into a CSV file in the reports/ directory.
        Demonstrates CSV writing with csv.writer.
        """
        filepath = os.path.join(REPORTS_DIR, filename)
        try:
            with open(filepath, "w", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerow(headers)
                for row in rows:
                    if isinstance(row, dict):
                        writer.writerow([row.get(h, "") for h in headers])
                    else:
                        writer.writerow(row)
            StorageManager.log_activity(f"Exported CSV report: {filename}")
            return filepath
        except OSError as e:
            StorageManager.log_activity(f"Failed exporting CSV {filename}: {e}")
            raise

    @staticmethod
    def create_binary_backup(backup_name: str = None) -> str:
        """
        Demonstrates binary file operations ('rb' and 'wb') to back up application data.
        Packs all JSON data files into a single binary backup or archive.
        """
        if not backup_name:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            backup_name = f"lifesync_backup_{timestamp}.bak"
        backup_path = os.path.join(BACKUP_DIR, backup_name)

        # Gather all JSON data into an aggregated payload
        all_data = {}
        for fname in os.listdir(DATA_DIR):
            if fname.endswith(".json"):
                fpath = os.path.join(DATA_DIR, fname)
                try:
                    with open(fpath, "rb") as bf:
                        all_data[fname] = bf.read().decode("utf-8")
                except Exception as e:
                    StorageManager.log_activity(f"Backup warning for {fname}: {e}")

        # Write to binary file
        payload_bytes = json.dumps(all_data).encode("utf-8")
        with open(backup_path, "wb") as bf:
            bf.write(payload_bytes)

        StorageManager.log_activity(f"Binary backup created: {backup_name}")
        return backup_path

    @staticmethod
    def restore_binary_backup(backup_path: str) -> bool:
        """
        Demonstrates reading binary files ('rb') and restoring JSON data files.
        """
        if not os.path.exists(backup_path):
            raise FileNotFoundError(f"Backup file not found: {backup_path}")

        with open(backup_path, "rb") as bf:
            payload_bytes = bf.read()

        payload_str = payload_bytes.decode("utf-8")
        all_data = json.loads(payload_str)

        for fname, content in all_data.items():
            fpath = os.path.join(DATA_DIR, fname)
            with open(fpath, "w", encoding="utf-8") as f:
                f.write(content)

        StorageManager.log_activity(f"Restored from backup: {os.path.basename(backup_path)}")
        return True

    @staticmethod
    def list_backups() -> list:
        """Returns a list of available backup files in the backups/ folder."""
        if not os.path.exists(BACKUP_DIR):
            return []
        files = [f for f in os.listdir(BACKUP_DIR) if f.endswith(".bak")]
        files.sort(reverse=True)
        return files
