import csv

def porcentaje_registros_nulos(path_archivo, delimiter, encoding="utf-8"):
    """
    Retorna para cada columna el porcentaje de registros nulos (vacíos).

    Un valor se considera nulo si es cadena vacía o solo espacios.

    Retorna:
        dict[str, float]: {columna: porcentaje_nulos}
    """
    with open(path_archivo, encoding=encoding, newline="") as f:
        reader = csv.reader(f, delimiter=delimiter)

        # 1) Encabezados
        headers = next(reader)
        n_cols = len(headers)

        # 2) Contadores
        total_registros = 0
        nulos_por_col = [0] * n_cols

        # 3) Iterar filas (sin cargar todo a memoria)
        for row in reader:
            total_registros += 1

            # Si la fila viene más corta que headers, faltantes cuentan como nulos
            if len(row) < n_cols:
                row = row + [""] * (n_cols - len(row))

            # Si viene más larga, ignoramos extras
            if len(row) > n_cols:
                row = row[:n_cols]

            for i, valor in enumerate(row):
                if valor.strip() == "":
                    nulos_por_col[i] += 1

        # 4) Si no hay registros, devolver 0.0 para todo
        if total_registros == 0:
            return {col: 0.0 for col in headers}

        # 5) Calcular porcentajes
        return {
            headers[i]: (nulos_por_col[i] / total_registros) * 100
            for i in range(n_cols)
        }
