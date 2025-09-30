import os
import sys
import unicodedata
import re
import tkinter as tk
from tkinter import messagebox

def normalizar(texto):
    if not texto:
        return ""
    texto = texto.strip().lower()
    return "".join(
        c for c in unicodedata.normalize("NFD", texto)
        if unicodedata.category(c) != "Mn"
    )

def construir_ruta_absoluta(base_dir, ruta_relativa):
    base_dir = os.path.expanduser(os.path.expandvars(base_dir.replace("\\", "/").strip()))
    ruta_relativa = ruta_relativa.replace("\\", "/").strip().lstrip("/\\")
    return os.path.normpath(os.path.join(base_dir, ruta_relativa))

def abrir_directorio(ruta):
    if os.path.isdir(ruta):
        try:
            os.startfile(ruta)
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo abrir la ruta:\n{e}")
    else:
        messagebox.showwarning("Ruta inválida", f"La ruta no existe:\n{ruta}")
