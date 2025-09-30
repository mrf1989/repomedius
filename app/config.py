import os
import json

APP_NAME = "repomedius"
CONFIG_DIR = os.path.join(os.getenv("APPDATA"), APP_NAME)
CONFIG_FILE = os.path.join(CONFIG_DIR, "config.json")

def guardar_config(config):
    os.makedirs(CONFIG_DIR, exist_ok=True)
    config["BASE_DIR"] = config["BASE_DIR"].replace("\\", "/").strip()
    with open(CONFIG_FILE, "w", encoding="utf-8") as f:
        json.dump(config, f, indent=4)

def cargar_config():
    if os.path.exists(CONFIG_FILE):
        with open(CONFIG_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    else:
        config = {"BASE_DIR": ""}
        guardar_config(config)
        return config
