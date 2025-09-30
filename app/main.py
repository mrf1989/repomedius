import os
import sys
import tkinter as tk
from tkinter import messagebox
from app import gui, config

def main():
    cfg = config.cargar_config()
    exe_dir = os.path.dirname(sys.executable if getattr(sys, "frozen", False) else __file__)
    archivo_excel = os.path.join(exe_dir, "repositorio.xlsm")

    if not os.path.exists(archivo_excel):
        messagebox.showerror("Error", f"No se encontró el archivo Excel:\n{archivo_excel}")
        sys.exit(1)

    root = tk.Tk()
    app = gui.BuscadorGUI(root, cfg, archivo_excel)
    root.mainloop()

if __name__ == "__main__":
    main()
