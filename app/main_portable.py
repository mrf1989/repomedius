import os
import sys
import tkinter as tk
from tkinter import messagebox
from app import gui
from app import config_portable as config  # ← versión portable de configuración

def main():
    # Cargar configuración portable (config.json junto al .exe)
    cfg = config.cargar_config()

    # Determinar la ruta del Excel (junto al .exe)
    exe_dir = os.path.dirname(sys.executable if getattr(sys, "frozen", False) else __file__)
    archivo_excel = os.path.join(exe_dir, "repositorio.xlsm")

    # Comprobar que existe el Excel
    if not os.path.exists(archivo_excel):
        messagebox.showerror(
            "Error",
            f"No se encontró el archivo 'repositorio.xlsm' en:\n{archivo_excel}\n\n"
            "Por favor, colóquelo en el mismo directorio que el ejecutable."
        )
        sys.exit(1)

    # Inicializar GUI
    root = tk.Tk()
    app = gui.BuscadorGUI(root, cfg, archivo_excel)
    root.mainloop()

if __name__ == "__main__":
    main()
