import csv 
import os
from pathlib import Path
from datetime import datetime
from ejercicio_4_b import inicializar_registro
from ejercicio_4_c import definir_parametros_validacion, validar_registro
from ejercicio_4_d import construir_registro_con_id 


def construir_processed_path(raw_path):
    root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    return os.path.join(root, "processed_datasets", os.path.basename(raw_path))


def obtener_base_path(raw_path, processed_path):
    return processed_path if os.path.exists(processed_path) else raw_path


def leer_headers_csv(path_archivo, delimiter, encoding="utf-8"):
    with open(path_archivo, encoding=encoding, newline="") as f:
        reader = csv.reader(f, delimiter=delimiter)
        return next(reader)


def ingresar_registro_por_teclado(raw_path, delimiter, id_col="occurrenceID", encoding="utf-8"):
    """
    4.f: pedir valores por teclado para completar un registro dict.
    """
    registro = inicializar_registro(raw_path, delimiter, id_col=id_col, encoding=encoding)

    headers = leer_headers_csv(raw_path, delimiter, encoding=encoding)

    print("\nIngresá valores (ENTER para dejar vacío).")
    for col in headers:
        if col == id_col:
            continue
        registro[col] = input(f"{col}: ").strip()

    parametros = definir_parametros_validacion(raw_path, delimiter)
    if not validar_registro(registro, parametros):    
        raise ValueError("Registro inválido según validaciones 4.c")

    return registro


def insertar_registro_y_actualizar_processed(raw_path, delimiter, id_col="occurrenceID", encoding="utf-8"):
    
    processed_path = construir_processed_path(raw_path)

    if os.path.exists(processed_path):
        base_path = processed_path
    else:
        base_path = raw_path

    os.makedirs(os.path.dirname(processed_path), exist_ok=True)

    with open(base_path, encoding=encoding, newline="") as f_in:
        reader = list(csv.reader(f_in, delimiter=delimiter))

    headers = reader[0]
    filas = reader[1:]

    registro = ingresar_registro_por_teclado(raw_path, delimiter, id_col=id_col, encoding=encoding)

    _, fila_nueva = construir_registro_con_id(
        registro_sin_id=registro,
        base_path=raw_path,
        processed_path=processed_path,
        delimiter=delimiter,
        id_col=id_col
    )

    if len(fila_nueva) != len(headers):
        raise ValueError("La fila nueva no coincide con el número de columnas")

    filas.append(fila_nueva)

    with open(processed_path, "w", encoding=encoding, newline="") as f_out:
        writer = csv.writer(f_out, delimiter=delimiter)
        writer.writerow(headers)
        writer.writerows(filas)

    return processed_path

# Función clave para la integración con Streamlit.

def insertar_registro_desde_formulario(
    raw_path,
    registro,
    delimiter,
    id_col="occurrenceID",
    encoding="utf-8"
):
    """
    Inserta un registro proveniente de la interfaz (Streamlit),
    reutilizando la lógica de la Parte 1.

    - decide base (processed si existe, sino raw)
    - genera ID (4.d)
    - escribe nuevo dataset en processed_datasets (4.f corregido)
    """

    processed_path = construir_processed_path(raw_path)

    # 2) elegir base
    if os.path.exists(processed_path):
        base_path = processed_path
    else:
        base_path = raw_path

    # 3) asegurar carpeta
    os.makedirs(os.path.dirname(processed_path), exist_ok=True)

    # 4) leer dataset en memoria (CLAVE)
    with open(base_path, encoding=encoding, newline="") as f_in:
        reader = list(csv.reader(f_in, delimiter=delimiter))

    headers = reader[0]
    filas = reader[1:]

    # 5) construir fila nueva (4.d)
    _, fila_nueva = construir_registro_con_id(
        registro_sin_id=registro,
        base_path=raw_path,          # importante: raw para lógica de ID
        processed_path=processed_path,
        delimiter=delimiter,
        id_col=id_col
    )

    # 6) validación de consistencia
    if len(fila_nueva) != len(headers):
        raise ValueError(
            f"La fila nueva tiene {len(fila_nueva)} columnas, pero el dataset tiene {len(headers)}."
        )

    # 7) agregar fila
    filas.append(fila_nueva)

    # 8) escribir dataset completo
    with open(processed_path, "w", encoding=encoding, newline="") as f_out:
        writer = csv.writer(f_out, delimiter=delimiter)
        writer.writerow(headers)
        writer.writerows(filas)

    # logging

    ROOT = Path(__file__).resolve().parent.parent
    LOG_PATH = ROOT / "logs" / "operations.log"

    os.makedirs(LOG_PATH.parent, exist_ok=True)

    with open(LOG_PATH, "a", encoding="utf-8") as log_file:
        log_file.write(
            f"{datetime.now()} | INSERT | dataset={os.path.basename(processed_path)}\n"
        )

    return processed_path
