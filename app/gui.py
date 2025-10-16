import os
import sys
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from app.search import buscar_en_excel
from app.utils import abrir_directorio
import subprocess

class BuscadorGUI:
    def __init__(self, root, config, archivo_excel):
        self.root = root
        self.config = config
        self.base_dir = config.get("BASE_DIR", "")
        self.archivo_excel = archivo_excel

        self.root.title("RepoMediUS")

        if not getattr(sys, "frozen", False):
            if os.path.exists("favicon.ico"):
                self.root.iconbitmap("favicon.ico")

        self.tree_abs_paths = {}

        # Menú
        menubar = tk.Menu(root)
        root.config(menu=menubar)
        menu_edition = tk.Menu(menubar, tearoff=0)
        menu_config = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Edición", menu=menu_edition)
        menubar.add_cascade(label="Configuración", menu=menu_config)
        menu_config.add_command(label="Cambiar directorio base", command=self.cambiar_base_dir)
        menu_config.add_command(label="Recargar categorías desde Excel", command=self.recargar_categorias_desde_excel)
        menu_edition.add_command(label="Abrir repositorio de recursos", command=self.abrir_excel)

        # Frame superior
        frame_input = tk.Frame(root)
        frame_input.pack(pady=10, fill="x")

        tk.Label(frame_input, text="Categoría:").pack(side=tk.LEFT, padx=5)
        self.categorias = [
            "Todas", "Estudiantes", "Profesores", "Espacios",
            "Personaje", "Investigación", "Cultura",
            "Institucional", "Convenios", "Honoris Causa"
        ]
        self.combo_categoria = ttk.Combobox(frame_input, values=self.categorias, state="readonly", width=25)
        self.combo_categoria.set("Todas")
        self.combo_categoria.pack(side=tk.LEFT, padx=5)

        tk.Label(frame_input, text="Buscar término:").pack(side=tk.LEFT, padx=5)
        self.entry = tk.Entry(frame_input, width=40)
        self.entry.pack(side=tk.LEFT, padx=5)

        tk.Button(frame_input, text="Buscar", command=self.buscar).pack(side=tk.LEFT, padx=5)

        # Treeview
        columns = ("Nº", "Términos", "Categorías", "Ruta")
        self.tree = ttk.Treeview(root, columns=columns, show="headings", height=20)
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=200 if col != "Nº" else 40, anchor="w")
        self.tree.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)
        self.tree.bind("<Double-1>", self.abrir_seleccion)

        self.label_base = tk.Label(root, text=f"Directorio base actual: {self.base_dir}", fg="blue")
        self.label_base.pack(pady=5)

    def buscar(self):
        termino = self.entry.get().strip()
        categoria = self.combo_categoria.get()

        if not self.base_dir:
            messagebox.showwarning("Configuración", "Configure el directorio base en el menú Configuración.")
            return

        resultados = buscar_en_excel(self.archivo_excel, termino, categoria, self.base_dir)
        self.tree.delete(*self.tree.get_children())
        self.tree_abs_paths.clear()

        if not resultados:
            self.tree.insert("", tk.END, values=("❌", "No se encontraron resultados", "", ""))
            return

        for i, (texto, categorias_str, ruta_rel, ruta_abs) in enumerate(resultados, start=1):
            self.tree.insert("", tk.END, values=(i, texto, categorias_str, ruta_rel))
            self.tree_abs_paths[i] = ruta_abs

    def abrir_seleccion(self, event):
        sel = self.tree.selection()
        if not sel:
            return
        item = self.tree.item(sel[0])
        num = item["values"][0]
        ruta_abs = self.tree_abs_paths.get(num)
        if ruta_abs:
            abrir_directorio(ruta_abs)

    def cambiar_base_dir(self):
        nueva_ruta = filedialog.askdirectory(title="Selecciona la nueva ruta base")
        if nueva_ruta:
            self.base_dir = nueva_ruta
            self.config["BASE_DIR"] = nueva_ruta
            from app import config, config_portable
            # Guardar con el módulo correcto
            if "portable" in sys.argv[0].lower():
                config_portable.guardar_config(self.config)
            else:
                config.guardar_config(self.config)
            self.label_base.config(text=f"Directorio base actual: {self.base_dir}")
            messagebox.showinfo("Configuración", f"✅ Directorio base actualizado:\n{nueva_ruta}")

    def recargar_categorias_desde_excel(self):
        from openpyxl import load_workbook
        import re
        cats = set()
        wb = load_workbook(self.archivo_excel, read_only=True)
        ws = wb.active
        for fila in ws.iter_rows(min_row=2):
            val = fila[4].value
            if val:
                for p in re.split(r"[,;]+", str(val)):
                    p = p.strip()
                    if p:
                        cats.add(p)
        wb.close()
        self.combo_categoria['values'] = ["Todas"] + sorted(cats)
        self.combo_categoria.set("Todas")
        messagebox.showinfo("Categorías", "Categorías recargadas desde Excel.")

    def abrir_excel(self):
        try:
            subprocess.Popen(['start', '', self.archivo_excel], shell=True)
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo abrir el Excel:\n{e}")
