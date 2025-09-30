import os
import sys
import json

if getattr(sys, "frozen", False):
    BASE_DIR_APP = os.path.dirname(sys.executable)
else:
    BASE_DIR_APP = os.path.dirname(os.path.abspath(__file__))

CONFIG_FILE = os.path.join(BASE_DIR_APP, "config.json")

def guardar_config(config):
    config["BASE_DIR"] = config["BASE_DIR"].replace("\\", "/").strip()
    with open(CONFIG_FILE, "w", encoding="utf-8") as f:
        json.dump(config, f, indent=4)

def cargar_config():
    if os.path.exists(CONFIG_FILE):
        with open(CONFIG_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    else:
        # Configuración inicial con instrucciones para el usuario
        config = {
            "BASE_DIR": "C:/Ruta/a/tu/OneDrive compartido (edítame en config.json)"
        }
        guardar_config(config)
        return config
