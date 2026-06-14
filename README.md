# Trabajo Integrador 2026 – Taller de Lenguajes (Python)

Trabajo **integrador** de la materia **Taller de Lenguajes (Python)**, cursada en la
**Facultad de Informática** de la **Universidad Nacional de La Plata (UNLP)** — La Plata,
Argentina. Desarrollado por el **grupo 52** (turno virtual) como cierre de la cursada:
integra en un único proyecto los contenidos vistos a lo largo de la materia.

## Alumnos
   - Pedro Capoccetti
   - Eliseo Chiavassa
   - Ignacio Guichon
   - Juan Ignacio Ron

## 1. Descripción

El trabajo reúne, en un mismo proyecto, los temas centrales de la materia: programación en
Python, manejo de estructuras de datos, procesamiento de información, e ingeniería y limpieza
de datos, hasta llegar a la visualización y el análisis interactivo.

Como caso de aplicación se trabaja sobre **datasets reales de biodiversidad** —registros de
aves y observaciones de naturaleza provenientes de la **Colección Ornitológica del IADIZA
(CCT CONICET Mendoza)**, **iNaturalist** y **xeno-canto**—, sobre los que se realiza:

- **Resolución de ejercicios prácticos** en Python (estructuras de datos, procesamiento de
  información y buenas prácticas), documentados y resueltos en notebooks de Jupyter.
- **Ingeniería y limpieza de datos**: normalización y transformación de los datasets crudos
  (`raw_datasets`) hacia datasets procesados (`processed_datasets`) listos para analizar.
- **Análisis y visualización** de los datos, con mapas geográficos (*folium*) y gráficos
  interactivos (*plotly*).
- Una **aplicación interactiva en Streamlit** que integra lo anterior y permite explorar los
  registros: búsqueda, gestión de registros y visualización de reportes y gráficos.

Stack principal: **Python** con *pandas*, *Jupyter*, *Streamlit*, *folium* y *plotly*.

## 2. Instrucciones

### 2.1 Requisitos

- Python 3.12 instalado.
- pip instalado.

### 2.2 Instalación

- Clonar el repositorio de Gitlab. Desde bash
```bash
git clone https://gitlab.catedras.linti.unlp.edu.ar/python-2026/proyectos/grupo52/code
cd code
```

### 2.3 Configuración de datasets

- Descargar los datasets del siguiente repositorio: https://archivos.linti.unlp.edu.ar/index.php/s/rPG30E5wUwy6Xbo

#### 2.3.1 IADIZA

- Para `Colección Ornitológica del IADIZA-CCT CONICET Mendoza IADIZA-COI.zip`, la carpeta creada luego de descomprimirse debe ser renombrada como `Iadiza`.
- En su interior, el archivo `occurrence.txt` debe renombrarse como `occurrence.iadiza.txt`.

#### 2.3.2 INATURALIST

- Para `inaturalist-filtered.zip`, la carpeta creada luego de descomprimirse debe ser renombrada como `Inaturalist`.
- En su interior, el archivo `observations.csv` debe renombrarse como `observations.inaturalist.csv`.

#### 2.3.3 XENOCANTO

- Para `xeno-canto-bird-sounds-filtered.zip`, la carpeta creada luego de descomprimirse debe ser renombrada como `xenocanto`.
- En su interior, el archivo `occurrence.txt` debe renombrarse como `occurrence.xeno-canto.txt`.

#### 2.3.4 Estructura resultante

- Una vez descargados los archivos .zip, descomprimidos, renombrados sus carpetas y sus archivos, insertarlos dentro de la carpeta `raw_datasets`.
- La estructura resultante debe ser la siguiente:
```text
code/
├── app/
├── documentation/
├── logs/
├── notebooks/
├── processed_datasets/
├── raw_datasets/
│   ├── Iadiza/
│   │   └── occurrence.iadiza.txt
│   ├── Inaturalist/
│   │   └── observations.inaturalist.csv
│   └── xenocanto/
│       └── occurrence.xeno-canto.csv
└── src/
```

### 2.4 Creación del entorno virtual e instalación de dependencias

- Abrir una terminal.
- Navegar hasta la carpeta del proyecto descargado, "code".
- Crear entorno virtual:
  - Linux / Mac: `python3 -m venv .venv`
  - Windows: `python -m venv .venv`
- Localizado en la carpeta donde se encuentra creado el entorno virtual, activarlo:
    - Windows: .venv\Scripts\activate
    - Linux / Mac: source .venv/bin/activate
- Instalar las dependencias contenidas en **requirements.txt** a través de cmd con el comando "pip install -r requirements.txt".
    
## 3. Estructura del proyecto

- El ejercicio 1 se encuentra resuelto dentro de la carpeta `documentation`, mediante distintos archivos markdown.
- Los ejercicios 2-7 se encuentran resueltos en la carpeta `notebooks`, para los cuales:
    * Ejecutar Jupyter con el comando "jupyter-lab" y ejecutar los notebooks para visualizar los resultados.
    * Para cada notebook, ejecutar celdas con el botón "Run All" para comprobar resultado.
    * ACLARACIÓN: En algunos ejercicios se solicita el ingreso de valores por teclado.
- El ejercicio 8 consiste en una aplicación de Streamlit.
    * Para su ejecución, ingresar en *bash* el comando ``
```bash
py -3.13 -m streamlit run app/main.py
```