import json
from pathlib import Path

DEFAULT_CONFIG_PATH= Path("config.json")

def load_config(config_path : Path =DEFAULT_CONFIG_PATH)->dict:
    
    if not config_path.exists():
        raise FileNotFoundError("File config is not found")
        
    with config_path.open("r",encoding="utf-8") as f:
        config = json.load(f)
        
    if"database_path" not in config: 
        raise ValueError("There is no database_path")
        
    config.setdefault("reports_dir","reports")
    return config