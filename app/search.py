import re
from openpyxl import load_workbook
from app.utils import normalizar, construir_ruta_absoluta

def split_categorias(raw):
    if not raw:
        return [], []
    parts = [p.strip() for p in re.split(r"[,;]+", str(raw)) if p.strip()]
    normalized = [normalizar(p) for p in parts]
    return parts, normalized

def buscar_en_excel(archivo_excel, termino, categoria_seleccionada, base_dir,
                    col_categoria=1, col_termino=2, col_ruta=3):
    resultados = []
    palabras_busqueda = [normalizar(p) for p in termino.split() if p]
    cat_sel_norm = normalizar(categoria_seleccionada)

    wb = load_workbook(archivo_excel, read_only=True)
    ws = wb.active

    for fila in ws.iter_rows(min_row=2):
        celda_categoria = fila[col_categoria - 1]
        celda_termino = fila[col_termino - 1]
        celda_ruta = fila[col_ruta - 1]

        if not (celda_categoria.value and celda_termino.value and celda_ruta.value):
            continue

        categorias_display, categorias_norm = split_categorias(celda_categoria.value)

        if cat_sel_norm and cat_sel_norm != "todas":
            if cat_sel_norm not in categorias_norm:
                continue

        texto_original = str(celda_termino.value)
        ruta_relativa = str(celda_ruta.value)
        ruta_absoluta = construir_ruta_absoluta(base_dir, ruta_relativa)

        texto_norm = normalizar(texto_original)
        if palabras_busqueda:
            coincide = any(p in texto_norm for p in palabras_busqueda)
        else:
            coincide = True

        if coincide:
            resultados.append((texto_original, ", ".join(categorias_display), ruta_relativa, ruta_absoluta))

    wb.close()
    return resultados
