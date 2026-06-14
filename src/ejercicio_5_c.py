import csv

def actualizar_registro_multiple(path_entrada, delimiter, path_salida, occurrence_id, cambios):
    """
    La función recibe los siguientes parámetros:
    - path_entrada: ubicación del dataset de origen donde se buscarán el id y la columna ingresadas.
    - delimiter: delimiter del archivo del dataset.
    - path_salida: ubicación del dataset donde se guardará el valor modificado para el id y las columnas ingresadas.
    - occurrence_id: id del registro.
    - cambios: dict con los cambios a realizarse, donde las keys son las columnas y los valores los nuevos valores.
    La función genera una copia del dataset en el path de destino con los valores actualizados para la columna-id ingresado.

    Funciona incluso si path_entrada y path_salida son el mismo archivo.
    """
    with open(path_entrada, encoding="utf-8") as f_in:
        lector = csv.DictReader(f_in, delimiter=delimiter)
        campos = lector.fieldnames

        with open(path_salida, "w", encoding="utf-8", newline="") as f_out:
            escritor = csv.DictWriter(f_out, fieldnames=campos, delimiter=delimiter)
            escritor.writeheader()

            # Actualización a partir del Ejercicio 7
            cantidad_registros_actualizados = 0
            for fila in lector:
                if fila.get("occurrenceID") == occurrence_id:
                    cantidad_registros_actualizados += 1
                    cambios_validos = {col: val for col, val in cambios.items() if col in campos}
                    for col, val in cambios_validos.items():
                        fila[col] = val
                    print(f"Actualizado {occurrence_id} con cambios: {cambios_validos}")
                escritor.writerow(fila)
    
    return cantidad_registros_actualizados

import csv
import os


def actualizar_registro_multiple(path_entrada, delimiter, path_salida, occurrence_id, cambios):
    """
    La función recibe los siguientes parámetros:
    - path_entrada: ubicación del dataset de origen donde se buscarán el id y la columna ingresadas.
    - delimiter: delimiter del archivo del dataset.
    - path_salida: ubicación del dataset donde se guardará el valor modificado para el id y las columnas ingresadas.
    - occurrence_id: id del registro.
    - cambios: dict con los cambios a realizarse, donde las keys son las columnas y los valores los nuevos valores.
    La función genera una copia del dataset en el path de destino con los valores actualizados para la columna-id ingresado.    Funciona incluso si path_entrada y path_salida son el mismo archivo.
    """

    cantidad_registros_actualizados = 0

    with open(path_entrada, encoding="utf-8", newline="") as f_in:
        lector = csv.DictReader(f_in, delimiter=delimiter)
        campos = lector.fieldnames
        if "occurrenceID" not in campos:
            raise ValueError("La columna 'occurrenceID' no existe.")
        columnas_invalidas = [col for col in cambios if col not in campos]
        if columnas_invalidas:
            raise ValueError(f"Las siguientes columnas no existen: {columnas_invalidas}")
        path_auxiliar = path_salida + ".tmp"

        with open(path_auxiliar, "w", encoding="utf-8", newline="") as f_out:
            escritor = csv.DictWriter(
                f_out,
                fieldnames=campos,
                delimiter=delimiter
            )
            escritor.writeheader()
            for fila in lector:
                if fila.get("occurrenceID") == occurrence_id:
                    cantidad_registros_actualizados += 1

                    for columna, nuevo_valor in cambios.items():
                        fila[columna] = nuevo_valor
                escritor.writerow(fila)

    os.replace(path_auxiliar, path_salida)
    return cantidad_registros_actualizados