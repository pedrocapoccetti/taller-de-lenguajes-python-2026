import csv
import os
from datetime import datetime

from filepaths import IADIZA_PATH, INATURALIST_PATH, XENOCANTO_PATH, LOGS_PATH
from ejercicio_5_b import actualizar_registro
from ejercicio_5_c import actualizar_registro_multiple
from ejercicio_5_d import validar_campo
from ejercicio_6_a import eliminar_por_id
from ejercicio_6_b import eliminar_por_valores
from ejercicio_6_c import eliminar_por_condicion

# ---------------------------------------------------------
# Funciones generales
# ---------------------------------------------------------

def mapear_dataset_path(path):
    if path == IADIZA_PATH:
        return "Iadiza"
    elif path == INATURALIST_PATH:
        return "iNaturalist"
    elif path == XENOCANTO_PATH:
        return "Xeno-canto"
    return "Desconocido"


def registrar_en_log(dataset, tipo_operacion, n_registros, status):
    """Registra una operación en el archivo de logs."""
    existe = os.path.exists(LOGS_PATH) and os.path.getsize(LOGS_PATH) > 0
    fieldnames = ["fecha_hora", "dataset", "tipo_operacion", "n_registros", "status"]

    with open(LOGS_PATH, "a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames, delimiter="|")
        if not existe:
            writer.writeheader()
        writer.writerow({
            "fecha_hora": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "dataset": dataset,
            "tipo_operacion": tipo_operacion,
            "n_registros": n_registros,
            "status": status
        })

# ---------------------------------------------------------
# 7.A - Fecha y hora actual
# ---------------------------------------------------------

def retornar_fecha_hora_actual():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

# ---------------------------------------------------------
# 7.D - Actualización con validación y log
# ---------------------------------------------------------

def actualizar_registro_validado_log(path_entrada, delimiter, path_salida, id_buscado, columna, nuevo_valor):
    dataset = mapear_dataset_path(path_entrada)
    es_valido, mensaje = validar_campo(path_entrada, columna, nuevo_valor)

    if not es_valido:
        print("Error de validación:", mensaje)
        registrar_en_log(dataset, "UPDATE", 0, "ERROR")
        return

    actualizar_registro(path_entrada, delimiter, path_salida, id_buscado, columna, nuevo_valor)
    registrar_en_log(dataset, "UPDATE", 1, "OK")


def actualizar_registro_multiple_validado_log(path_entrada, delimiter, path_salida, id_buscado, cambios):
    dataset = mapear_dataset_path(path_entrada)
    errores = []

    for columna, nuevo_valor in cambios.items():
        es_valido, mensaje = validar_campo(path_entrada, columna, nuevo_valor)
        if not es_valido:
            errores.append(mensaje)

    if errores:
        print("Error de validación: no se aplicó ningún cambio.")
        for error in errores:
            print(" ->", error)
        registrar_en_log(dataset, "UPDATE", 0, "ERROR")
        return

    actualizar_registro_multiple(path_entrada, delimiter, path_salida, id_buscado, cambios)
    registrar_en_log(dataset, "UPDATE", len(cambios), "OK")

# ---------------------------------------------------------
# 7.E - Eliminación con log
# ---------------------------------------------------------

def eliminar_por_id_log(path_entrada, path_salida, id_buscado, delimiter="\t"):
    dataset = mapear_dataset_path(path_entrada)
    encontrado = False

    with open(path_entrada, encoding="utf-8-sig") as f:
        for fila in csv.DictReader(f, delimiter=delimiter):
            if fila.get("occurrenceID", "").strip() == id_buscado.strip():
                encontrado = True
                break

    if not encontrado:
        print(f"Error: ID no encontrado -> {id_buscado}")
        registrar_en_log(dataset, "DELETE", 0, "ERROR")
        return

    eliminar_por_id(path_entrada, path_salida, id_buscado, delimiter)
    registrar_en_log(dataset, "DELETE", 1, "OK")


def eliminar_por_valores_log(path_entrada, path_salida, columna, valores, delimiter="\t"):
    dataset = mapear_dataset_path(path_entrada)
    valores_normalizados = [v.strip() for v in valores]
    encontrados = 0

    with open(path_entrada, encoding="utf-8-sig") as f:
        for fila in csv.DictReader(f, delimiter=delimiter):
            if fila.get(columna, "").strip() in valores_normalizados:
                encontrados += 1

    if encontrados == 0:
        print(f"Error: Ningún registro encontrado con valores -> {valores}")
        registrar_en_log(dataset, "DELETE", 0, "ERROR")
        return

    eliminar_por_valores(path_entrada, path_salida, columna, valores, delimiter)
    registrar_en_log(dataset, "DELETE", encontrados, "OK")


def eliminar_por_condicion_log(path_entrada, path_salida, columnas, condicion, valor, delimiter="\t"):
    dataset = mapear_dataset_path(path_entrada)

    with open(path_entrada, encoding="utf-8-sig") as f:
        total_antes = sum(1 for _ in csv.DictReader(f, delimiter=delimiter))

    eliminar_por_condicion(path_entrada, path_salida, columnas, condicion, valor, delimiter)

    with open(path_salida, encoding="utf-8") as f:
        total_despues = sum(1 for _ in csv.DictReader(f, delimiter=delimiter))

    eliminados = total_antes - total_despues
    status = "OK" if eliminados > 0 else "ERROR"

    registrar_en_log(dataset, "DELETE", eliminados, status)

    if eliminados == 0:
        print("No se eliminó ningún registro con la condición indicada.")
