import csv

def validar_registros_uncertainty(path_archivo, delimiter, encoding="utf-8"):

    resultados = {
        "no_numerico": [],
        "negativo": [],
        "muy_grande": []
    }
    
    with open(path_archivo, newline='', encoding=encoding) as f:
        reader = csv.reader(f, delimiter=delimiter)

        headers = next(reader)

        if "coordinateUncertaintyInMeters" not in headers:
            print("La columna 'coordinateUncertaintyInMeters' no se encuentra en el dataset.")
            return resultados
        
        indice_columna = headers.index("coordinateUncertaintyInMeters")

        for i, row in enumerate(reader):
            if len(row) <= indice_columna:
                continue

            valor = row[indice_columna].strip()

            if valor == "":
                continue

            try:
                numero = float(valor)
                if numero < 0:
                    resultados["negativo"].append(i)
                elif numero > 100:  # Umbral para valores muy grandes
                    resultados["muy_grande"].append(i)
            except ValueError:
                resultados["no_numerico"].append(i)

    return resultados

