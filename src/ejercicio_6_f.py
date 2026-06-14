import csv
import os

from ejercicio_6_e import es_registro_conflictivo
from ejercicio_3_ab import buscar_columnas_longitud_latitud
from ejercicio_3_g import obtener_campos_de_fecha, obtener_campos_taxonomicos, obtener_indices_lista_de_campos


def sanitizar_dataset_con_informe(path_entrada, path_salida, delimiter):
    """
    Extiende sanitizar_dataset (6.E) informando además:
    - cantidad de registros eliminados
    - porcentaje sobre el total
    - motivo de eliminación

    Parámetros:
        path_entrada (str): ruta al dataset original.
        path_salida (str): ruta donde se guardará el dataset sanitizado.
        delimiter (str): separador de campos del dataset.
    
    Sanitiza el dataset línea por línea, evitando cargar todo en memoria.
    """

    lon_col, lat_col = buscar_columnas_longitud_latitud(path_entrada, delimiter)
    lista_fecha_col = obtener_indices_lista_de_campos(path_entrada, delimiter, obtener_campos_de_fecha(path_entrada))
    lista_taxo_col = obtener_indices_lista_de_campos(path_entrada, delimiter, obtener_campos_taxonomicos(path_entrada))

    os.makedirs(os.path.dirname(path_salida), exist_ok=True)

    ids_vistos = set()
    total = 0
    eliminados = 0
    motivos_conteo = {}

    with open(path_entrada, encoding="utf-8", newline="") as archivo_in, \
         open(path_salida, "w", encoding="utf-8", newline="") as archivo_out:

        lector = csv.reader(archivo_in, delimiter=delimiter)
        escritor = csv.writer(archivo_out, delimiter=delimiter)

        encabezado = next(lector)
        escritor.writerow(encabezado)  # escribo el header

        for row in lector:
            total += 1
            motivos = es_registro_conflictivo(row, lon_col, lat_col, lista_fecha_col, lista_taxo_col, ids_vistos)
            ids_vistos.add(row[0])

            if motivos:
                eliminados += 1
                for motivo in motivos:
                    motivos_conteo[motivo] = motivos_conteo.get(motivo, 0) + 1
            else:
                escritor.writerow(row)  # escribo inmediatamente

    porcentaje = (eliminados / total * 100) if total > 0 else 0

    print(f"Total de registros: {total}")
    print(f"Registros eliminados: {eliminados} ({porcentaje:.2f}%)")
    print("Motivos de eliminación:")
    for motivo, cantidad in motivos_conteo.items():
        print(f"  - {motivo}: {cantidad}")