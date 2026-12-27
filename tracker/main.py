from tracker.cli import run_cli
from tracker.config import load_config
from tracker.db import init_db


def main():
    config = load_config("config.json")
    db_path = config["database_path"]
    reports_dir = config["reports_dir"]

    init_db(db_path)
    run_cli(db_path, reports_dir)


if __name__ == "__main__":
    main()