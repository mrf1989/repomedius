# 🗂️ RepoMediUS

> **RepoMediUS** es una herramienta de escritorio para **buscar rápidamente rutas de recursos en un archivo Excel**.  
> Incluye interfaz gráfica, filtros por categoría, apertura directa de carpetas y del propio Excel.  
> Está diseñada para funcionar tanto en **modo instalado** como en **modo portable**, sin necesidad de conocimientos técnicos por parte del usuario final.


## 📋 Características principales

- 🔍 **Búsqueda por término** en un archivo Excel de referencia.  
- 🧠 **Filtro por categorías** (con opción “Todas” para búsqueda global).  
- 📁 **Apertura directa de carpetas** con doble clic.  
- ✍️ **Edición del Excel en vivo**, sin necesidad de recompilar.  
- 📊 Visualización en tabla con columnas: Nº, Término, Categorías y Ruta relativa.  
- 🧰 Configuración sencilla del **directorio base** desde la interfaz.  
- 🧭 Compatible con Windows 10 y 11.


## 🧱 Estructura del proyecto

```
RepoMediUS/
├── app/
│ ├── config.py
│ ├── config_portable.py
│ ├── gui.py
│ ├── main.py
│ ├── main_portable.py
│ ├── search.py
│ ├── utils.py
│ └── init.py
├── favicon.ico
├── requirements.txt
├── repomedius.spec
├── repomedius_portable.spec
└── build_script.py
```

## 📝 Estructura del Excel (`repositorio.xlsm`)

El archivo debe tener las siguientes columnas:

| Categoría              | Término                | Ruta relativa                                         |
|-------------------------|-------------------------|-------------------------------------------------------|
| Estudiantes, Espacios   | proyecto1              | \Diseño gráfico\alumni-bruselas                       |
| Estudiantes             | proyecto3 master       | \WEB\Fotos\Generales, portada y redes\2025\Septiembre |

- Se puede asignar **más de una categoría**, separadas por comas.  
- La **ruta relativa** se concatena con el **directorio base** configurado en la aplicación.


## 🧠 Requisitos de Python

Para ejecutar la versión de desarrollo:

```bash
pip install -r requirements.txt
python -m app.main
```

## 🧱 Compilación a .exe

El proyecto incluye dos modos:

### 🖥 Versión instalada (APPDATA)

Esta versión guarda la configuración en `%APPDATA%\repomedius`.

```bash
python build_script.py
```

El ejecutable se generará en:

```dist/RepoMediUS/RepoMediUS.exe```

### 💼 Versión portable

Esta versión guarda la configuración en el mismo directorio que el .exe (ideal para USB o carpetas compartidas):

```
python build_script.py
```


El ejecutable se generará en:

```dist/RepoMediUS-Portable/RepoMediUS-Portable.exe```


>⚠️ Nota: ambas versiones se generan con el mismo comando de build. El script crea los dos .exe usando los .spec correspondientes.


## 🧭 Icono personalizado

Para que el icono aparezca correctamente en la barra de tareas y escritorio:

- Usa un `.ico` que contenga **múltiples resoluciones**: 16×16, 32×32, 48×48, 256×256.

Incluye el archivo `favicon.ico` en la raíz del proyecto.

El `.spec` ya está configurado para incrustarlo.


## ⚙️ Configuración inicial

La primera vez que ejecutes RepoMediUS:

1. Ve al menú **Configuración → Cambiar directorio base**.

2. Selecciona la carpeta raíz que corresponde al OneDrive compartido.

3. La configuración quedará guardada para las próximas ejecuciones.

## 📌 Uso básico

1. **Selecciona una categoría** en el desplegable (o “Todas”).

2. **Escribe un término** en el campo de búsqueda.

3. Pulsa **Buscar** para listar coincidencias.

4. Haz **doble clic** en un resultado para abrir la carpeta.

5. Desde el menú, puedes **abrir directamente el Excel** para editarlo.

## 🛠 Mantenimiento de datos

El archivo `repositorio.xlsm` **no está empaquetado en el ejecutable**, por lo que puedes:

- Reemplazarlo con una versión actualizada.

- Editarlo directamente con Excel (desde la propia app).

- Sin necesidad de volver a compilar.

## 📄 Licencia

Este proyecto se distribuye internamente en la Universidad de Sevilla.

Puedes adaptarlo o extenderlo según tus necesidades institucionales.

## 🧠 Autoría

Desarrollado con ❤️ en Python y Tkinter.

Interfaz optimizada para equipos administrativos y de comunicación.
