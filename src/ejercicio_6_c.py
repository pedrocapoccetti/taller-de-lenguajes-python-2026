import csv
import os


def cumple_condicion(dato, condicion, valor):
    if condicion not in {"!=", "==", ">", ">=", "<", "<="}:
        raise ValueError(f"Condición inválida: {condicion}")

    try:
        dato = float(dato)
        valor = float(valor)
    except ValueError:
        dato = str(dato)
        valor = str(valor)

    if condicion == "==":
        return dato == valor
    elif condicion == "!=":
        return dato != valor
    elif condicion == ">":
        return dato > valor
    elif condicion == ">=":
        return dato >= valor
    elif condicion == "<":
        return dato < valor
    elif condicion == "<=":
        return dato <= valor

def eliminar_por_condicion(path_entrada, delimiter, path_salida, columnas, condicion, valor):
    """
    La función recibe los siguientes parámetros:
    - path_entrada: ubicación del dataset de origen donde se buscarán el id y la columna ingresadas.
    - delimiter: delimiter del archivo del dataset.
    - path_salida: ubicación del dataset donde se guardará el valor modificado para el id y las columnas ingresadas.
    - columnas: nombre de las columnas de interés.
    - condición:
                "!=" para indicar "distinto a".
                "==" para indicar "igual a".
                ">" para indicar "mayor a".
                ">=" para indicar "mayor o igual a".
                "<" para indicar "menor a".
                "<=" para indicar "menor o igual a".
    - valor: valor a ser comparado.

    La función genera una copia del dataset en el path de destino sin los registros que cumplan con la condición ingresada.
    Funciona incluso si path_entrada y path_salida son el mismo archivo.
    """

    if condicion not in {"!=", "==", ">", ">=", "<", "<="}:
        raise ValueError(f"Condición inválida: {condicion}")

    path_auxiliar = path_salida + ".tmp"

    with open(path_entrada, encoding="utf-8", newline="") as f_in:
        lector = csv.DictReader(f_in, delimiter=delimiter)
        campos = lector.fieldnames

        columnas_invalidas = [col for col in columnas if col not in campos]

        if columnas_invalidas:
            raise ValueError(f"Las siguientes columnas no existen: {columnas_invalidas}")

        with open(path_auxiliar, "w", encoding="utf-8", newline="") as f_out:
            escritor = csv.DictWriter(
                f_out,
                fieldnames=campos,
                delimiter=delimiter
            )

            escritor.writeheader()

            for fila in lector:
                eliminar = False

                for col in columnas:
                    dato = fila.get(col, "")

                    if cumple_condicion(dato, condicion, valor):
                        eliminar = True
                        break

                if not eliminar:
                    escritor.writerow(fila)

    os.replace(path_auxiliar, path_salida)