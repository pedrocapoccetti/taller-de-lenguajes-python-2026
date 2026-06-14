import csv

def cantidad_valores_distintos(path_archivo, nombre_columna, delimiter, encoding="utf-8"):
    """
    Retorna la cantidad de valores distintos de una columna dada.

    Si la columna no existe, retorna None e imprime un mensaje informativo.

    Retorna:
        int | None: cantidad de valores distintos o None si la columna no existe
    """
    with open(path_archivo, encoding=encoding, newline="") as f:
        reader = csv.reader(f, delimiter=delimiter)

        headers = next(reader)

        if nombre_columna not in headers:
            print(f"La columna '{nombre_columna}' no existe en el dataset.")
            return None

        indice = headers.index(nombre_columna)
        valores_distintos = set()

        for row in reader:
            if len(row) > indice:
                valor = row[indice].strip()
                if valor != "":
                    valores_distintos.add(valor)

        return len(valores_distintos)