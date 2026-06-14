from ejercicio_2 import obtener_columnas

def inicializar_registro(path, delimiter, id_col="occurrenceID", encoding="utf-8"):
    """
    4.B: Inicializa un registro como diccionario con todas las columnas del dataset.
    No considera el ID (por defecto occurrenceID), como pide la consigna.

    Retorna:
        dict {columna: ""} (valores vacíos listos para completar)
    """
    columnas = obtener_columnas(path, delimiter) 

    registro = {}
    for col in columnas:
        if col == id_col:
            continue
        registro[col] = ""  # inicialización con valor vacío

    return registro