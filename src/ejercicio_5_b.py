import csv
import os

def actualizar_registro(path_entrada, delimiter, path_salida, occurrence_id, columna, nuevo_valor):
    """
    La función recibe los siguientes parámetros:
    - path_entrada: ubicación del dataset de origen donde se buscarán el id y la columna ingresadas.
    - delimiter: delimiter del archivo del dataset.
    - path_salida: ubicación del dataset donde se guardará el valor modificado para el id y las columnas ingresadas.
    - occurrence_id: id del registro.
    - columna: nombre de la columna con el valor a modificar.
    - nuevo_valor: nuevo valor para el id-columna ingresado.
    La función genera una copia del dataset en el path de destino con los valores actualizados para la columna-id ingresado.
    
    Funciona incluso si path_entrada y path_salida son el mismo archivo.
    """

    cantidad_registros_actualizados = 0

    with open(path_entrada, encoding="utf-8", newline="") as f_in:
        lector = csv.DictReader(f_in, delimiter=delimiter)
        campos = lector.fieldnames

        # Validaciones
        if campos is None:
            raise ValueError("El archivo no tiene encabezado.")
        if columna not in campos:
            raise ValueError(f"La columna '{columna}' no existe.")
        if "occurrenceID" not in campos:
            raise ValueError("La columna 'occurrenceID' no existe.")

        # Archivo auxiliar
        path_auxiliar = path_salida + ".tmp"
        with open(path_auxiliar, "w", encoding="utf-8", newline="") as f_out:
            escritor = csv.DictWriter(
                f_out,
                fieldnames=campos,
                delimiter=delimiter
            )
            escritor.writeheader()
            for fila in lector:
                if fila["occurrenceID"] == occurrence_id:
                    fila[columna] = nuevo_valor
                    cantidad_registros_actualizados += 1
                escritor.writerow(fila)

    # Reemplaza archivo destino
    os.replace(path_auxiliar, path_salida)
    return cantidad_registros_actualizados