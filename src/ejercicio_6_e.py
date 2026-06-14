import csv
import os

from ejercicio_3_ab import buscar_columnas_longitud_latitud, detectar_valor_coordenada_incorrecto, detectar_coordenada_faltante, detectar_valor_faltante
from ejercicio_3_c import clasificar_fecha
from ejercicio_3_g import obtener_campos_de_fecha, obtener_campos_taxonomicos, obtener_indices_lista_de_campos
from constants import COORDENADAS_SUDAMERICA


def es_registro_conflictivo(row, lon_col, lat_col, lista_fecha_col, lista_taxo_col, ids_vistos):
    """
    Evalúa si un registro es conflictivo según las validaciones del ejercicio 3.
    Retorna una lista de motivos. Si está vacía, el registro es válido.

  """
    motivos = []

    if (detectar_valor_coordenada_incorrecto(row[lon_col], COORDENADAS_SUDAMERICA['LON_MIN_SA'], COORDENADAS_SUDAMERICA['LON_MAX_SA'])
            or detectar_valor_coordenada_incorrecto(row[lat_col], COORDENADAS_SUDAMERICA['LAT_MIN_SA'], COORDENADAS_SUDAMERICA['LAT_MAX_SA'])
            or detectar_coordenada_faltante(row[lon_col], row[lat_col])):
        motivos.append("coordenada inválida")

    for elemento in lista_fecha_col:
        categoria = clasificar_fecha(row[elemento])
        if categoria in ("Fecha con formato inválido", "Fecha futura"):
            motivos.append("fecha inválida")
            break

    if row[0] in ids_vistos:
        motivos.append("duplicado")

    # Comentamos la siguiente validación, ya que genera resultados muy escuetos.
    
    # for elemento in lista_taxo_col:
    #    if detectar_valor_faltante(row[elemento]):
    #        motivos.append("información taxonómica incompleta")
    #        break

    return motivos


def sanitizar_dataset(path_entrada, path_salida, delimiter):
    """
    Lee el dataset, elimina los registros conflictivos según todas las validaciones
    del ejercicio 3 y genera un nuevo archivo en processed_datasets.
    """
    lon_col, lat_col = buscar_columnas_longitud_latitud(path_entrada, delimiter)
    lista_fecha_col = obtener_indices_lista_de_campos(path_entrada, delimiter, obtener_campos_de_fecha(path_entrada))
    lista_taxo_col = obtener_indices_lista_de_campos(path_entrada, delimiter, obtener_campos_taxonomicos(path_entrada))

    with open(path_entrada, encoding="utf-8") as archivo_in:
        lector = csv.reader(archivo_in, delimiter=delimiter)
        encabezado = next(lector)
        filas = list(lector)

    filas_validas = [encabezado]
    ids_vistos = set()

    for row in filas:
        motivos = es_registro_conflictivo(row, lon_col, lat_col, lista_fecha_col, lista_taxo_col, ids_vistos)
        ids_vistos.add(row[0])
        if not motivos:
            filas_validas.append(row)

    os.makedirs(os.path.dirname(path_salida), exist_ok=True)

    with open(path_salida, "w", newline="", encoding="utf-8") as archivo_out:
        escritor = csv.writer(archivo_out, delimiter=delimiter)
        escritor.writerows(filas_validas)

    print("Dataset sanitizado correctamente.")
