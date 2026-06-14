import csv
import os
import uuid


def leer_headers(path_archivo, delimiter, encoding="utf-8"):
    with open(path_archivo, encoding=encoding, newline="") as f:
        reader = csv.reader(f, delimiter=delimiter)
        return next(reader)


def _es_entero(s):
    return s.isdigit()


def siguiente_id_autoincremental(path_archivo, id_col, delimiter, encoding="utf-8"):
    """
    Busca el máximo ID numérico existente en la columna id_col y retorna max+1.
    Si no puede (IDs vacíos/no numéricos), devuelve None.
    """
    with open(path_archivo, encoding=encoding, newline="") as f:
        reader = csv.reader(f, delimiter=delimiter)
        headers = next(reader)

        if id_col not in headers:
            return None

        idx = headers.index(id_col)
        max_id = None

        for row in reader:
            if len(row) <= idx:
                continue
            val = row[idx].strip()
            if _es_entero(val):
                num = int(val)
                if max_id is None or num > max_id:
                    max_id = num

        if max_id is None:
            return None

        return str(max_id + 1)
    

def generar_id_uuid(prefijo=None):
    """
    Genera un ID único. Si el prefijo no es None, lo antepone al UUID generado.
    """
    u = str(uuid.uuid4())
    return f"{prefijo}{u}" if prefijo else u

# NÚCLEO DEL 4D: Prepara registro
def preparar_registro_para_csv(registro_dict, headers, id_col=None, id_value=None):
    """
    Convierte un registro en forma de diccionario a una fila (lista).
    Retorna list[str]: fila lista para csv.writer.
    """
    fila = []
    for col in headers:
        if id_col is not None and col == id_col and id_value is not None:
            fila.append(str(id_value))
        else:
            # Si no está en el dict, se completa con vacío
            valor = registro_dict.get(col, "")
            fila.append("" if valor is None else str(valor))
    return fila


def construir_registro_con_id(
    registro_sin_id,
    base_path,
    processed_path,
    delimiter,
    id_col,
    encoding="utf-8",
    prefijo_uuid=None
):
    """
    Decide el ID y devuelve (id_value, fila_lista).
    """

    # Corrección: elijo el archivo processed si existe y si no, raw.
    if processed_path and os.path.exists(processed_path):
        path_para_ids = processed_path
    else:
        path_para_ids = base_path

    headers = leer_headers(path_para_ids, delimiter, encoding=encoding)

    id_value = siguiente_id_autoincremental(path_para_ids, id_col, delimiter, encoding=encoding)

    if id_value is None:
        id_value = generar_id_uuid(prefijo=prefijo_uuid)

    fila = preparar_registro_para_csv(
        registro_dict=registro_sin_id,
        headers=headers,
        id_col=id_col,
        id_value=id_value
    )

    return id_value, fila
