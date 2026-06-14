import csv
import os


def eliminar_por_id(path_entrada, delimiter, path_salida, occurrence_id):
    """
    La función recibe los siguientes parámetros:
    - path_entrada: ubicación del dataset de origen donde se buscarán el id y la columna ingresadas.
    - delimiter: delimiter del archivo del dataset.
    - path_salida: ubicación del dataset donde se guardará el valor modificado para el id y las columnas ingresadas.
    - occurrence_id: id del registro buscado.
    Genera una copia del dataset sin los registros cuyo occurrenceID coincida.
    Funciona incluso si path_entrada y path_salida son el mismo archivo.
    """
    encontrado = False
    path_auxiliar = path_salida + ".tmp"

    with open(path_entrada, encoding="utf-8", newline="") as f_in:
        lector = csv.DictReader(f_in, delimiter=delimiter)

        if "occurrenceID" not in lector.fieldnames:
            raise ValueError("La columna 'occurrenceID' no existe.")
        
        with open(path_auxiliar, "w", encoding="utf-8", newline="") as f_out:
            escritor = csv.DictWriter(
                f_out,
                fieldnames=lector.fieldnames,
                delimiter=delimiter
            )
            escritor.writeheader()
            for fila in lector:
                if str(fila.get("occurrenceID", "")).strip() != str(occurrence_id).strip():                    
                    escritor.writerow(fila)
                else:
                    encontrado = True

    os.replace(path_auxiliar, path_salida)

    if not encontrado:
        print(f"Error: ID no encontrado -> {occurrence_id!r}")
    else:
        print(f"Registro eliminado: {occurrence_id}")