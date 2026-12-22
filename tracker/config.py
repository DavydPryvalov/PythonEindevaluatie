import json
import os


def load_config(config_path="config.json"):
    if not os.path.exists(config_path):
        raise FileNotFoundError("File config is not found")

    with open(config_path, "r", encoding="utf-8") as file:
        config = json.load(file)

    if "database_path" not in config:
        raise ValueError("There is no database_path")

    if "reports_dir" not in config:
        config["reports_dir"] = "reports"

    return config