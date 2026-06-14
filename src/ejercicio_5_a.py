import csv

def buscar_registros(filtros, path, delimiter):
    """
    La función recibe los siguientes parámetros:
    - filtros: dict con {nombre_columna: valor_buscado}.
    - path: ubicación del dataset donde se buscaran los valores de las columnas.
    - delimiter: delimiter del archivo del dataset.
    Retorna los registros que cumplen con la condición de filtro por las columnas utilizadas.
    Si la columna no se encuentra en el archivo, lo informa en pantalla.
    """
    resultados = []
    with open(path, encoding="utf-8") as f:
        reader = csv.reader(f, delimiter=delimiter)
        columnas = next(reader)

        for col in filtros:
            if col not in columnas:
                print(f"Advertencia: columna '{col}' no encontrada en {path}")
                break
        else:
            indices = {col: columnas.index(col) for col in filtros}

            for row in reader:
                if all(
                    idx < len(row) and row[idx].strip() == str(valor).strip()
                    for col, valor in filtros.items()
                    for idx in [indices[col]]
                ):
                    resultados.append(dict(zip(columnas, row)))

    return resultados