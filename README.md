# Trabajo Integrador 2026 – Taller de Lenguajes (Python)

Repositorio del trabajo integrador del grupo 52, turno virtual.

## Alumnos:
   - Pedro Capoccetti
   - Eliseo Chiavassa
   - Ignacio Guichon
   - Juan Ignacio Ron

## 1. Descripción

Este proyecto contiene la resolución de una serie de ejercicios prácticos en Python orientados al uso de estructuras de datos, procesamiento de información y buenas prácticas de programación.
Además, realizaremos distintas operaciones de ingeniería y limpieza de datos, sumado a algunos ejercicios que dejan preparado el terreno para la visualización y análisis a través de Streamlit.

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