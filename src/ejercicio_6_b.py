import csv
import os


def eliminar_por_valores(path_entrada, delimiter, path_salida, columna, valores):
    """
    La función recibe los siguientes parámetros:
    - path_entrada: ubicación del dataset de origen donde se buscarán el id y la columna ingresadas.
    - delimiter: delimiter del archivo del dataset.
    - path_salida: ubicación del dataset donde se guardará el valor modificado para el id y las columnas ingresadas.
    - columna: nombre de la columna a ser buscada.
    - valores: lista de valores a buscar en la columna designada.
    La función genera una copia del dataset en el path de destino sin los registros con los valores ingresados en la columna designada.
    Funciona incluso si path_entrada y path_salida son el mismo archivo.
    """
    valores_normalizados = [v.strip() for v in valores]
    encontrado = False
    path_auxiliar = path_salida + ".tmp"
    
    with open(path_entrada, encoding="utf-8", newline="") as f_in:
        lector = csv.DictReader(f_in, delimiter=delimiter)

        if columna not in lector.fieldnames:
            raise ValueError(f"La columna '{columna}' no existe.")
        
        with open(path_auxiliar, "w", encoding="utf-8", newline="") as f_out:
            escritor = csv.DictWriter(
                f_out,
                fieldnames=lector.fieldnames,
                delimiter=delimiter
            )
            escritor.writeheader()
            for fila in lector:
                valor_fila = fila.get(columna, "").strip()
                if valor_fila not in valores_normalizados:
                    escritor.writerow(fila)
                else:
                    encontrado = True

    os.replace(path_auxiliar, path_salida)
    if not encontrado:
        print(f"Error: Ningún registro encontrado con valores -> {valores}")
    else:
        print(f"Registros eliminados en columna '{columna}' con valores {valores}")