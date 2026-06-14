import csv
from filepaths import IADIZA_PATH, INATURALIST_PATH, XENOCANTO_PATH
from ejercicio_3_ab import buscar_columnas_longitud_latitud
from ejercicio_3_h import validar_latitud, validar_longitud


# -----------------------------
# FUNCION BASE (3I)
# -----------------------------

def validar_coordenada(path, delimiter, tipo_coordenada):

    lon_index, lat_index = buscar_columnas_longitud_latitud(path, delimiter)

    if tipo_coordenada == "lat":
        index = lat_index
    elif tipo_coordenada == "lon":
        index = lon_index
    else:
        raise ValueError("tipo_coordenada debe ser 'lat' o 'lon'")

    coord_invalidas = 0
    
    with open(path, encoding="utf-8") as archivo:
        lector = csv.reader(archivo, delimiter=delimiter)
        next(lector)

        for fila in lector:
            valor = fila[index].strip()
    
            # ignorar valores faltantes
            if valor == "" or valor == "NA":
                continue
            
            if tipo_coordenada == "lon":
                if not validar_longitud(valor):
                    coord_invalidas += 1
            else:
                if not validar_latitud(valor):
                    coord_invalidas += 1

    return coord_invalidas



# -----------------------------
# EJECUCION
# -----------------------------

def ejecutar_3i():

    datasets = [
        ("IADIZA", IADIZA_PATH, "\t"),
        ("INATURALIST", INATURALIST_PATH, ","),
        ("XENOCANTO", XENOCANTO_PATH, ",")
    ]

    coordenadas = ["lat", "lon"]

    for coordenada in coordenadas:
        print(f"[ VALIDACION {coordenada.upper()} ]")
        print("-" * 40)

        for nombre, path, delimiter in datasets:
            invalidas = validar_coordenada(path, delimiter, coordenada)
            print(f"{nombre} - {coordenada} inválidas: {invalidas}")

        print("-" * 40)