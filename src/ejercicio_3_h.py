import csv
from filepaths import IADIZA_PATH, INATURALIST_PATH, XENOCANTO_PATH
from constants import COORDENADAS_SUDAMERICA

# Función reutilizada del ejercicio 3.A
from ejercicio_3_ab import buscar_columnas_longitud_latitud


# -----------------------------
# VALIDACIONES INDIVIDUALES
# -----------------------------

def validar_latitud(lat):
    try:
        lat = float(lat)
        return COORDENADAS_SUDAMERICA['LAT_MIN_SA'] <= lat <= COORDENADAS_SUDAMERICA['LAT_MAX_SA']
    except:
        return False


def validar_longitud(lon):
    try:
        lon = float(lon)
        return COORDENADAS_SUDAMERICA['LON_MIN_SA'] <= lon <= COORDENADAS_SUDAMERICA['LON_MAX_SA']
    except:
        return False


# -----------------------------
# FUNCION BASE (3H)
# -----------------------------

def validar_lat_lon(path, delimiter):

    lon_index, lat_index = buscar_columnas_longitud_latitud(path, delimiter)

    lat_invalidas = 0
    lon_invalidas = 0

    with open(path, encoding="utf-8") as archivo:
        lector = csv.reader(archivo, delimiter=delimiter)
        next(lector)

        for fila in lector:
            lat = fila[lat_index].strip()
            lon = fila[lon_index].strip()

            # ignorar valores faltantes
            if lat == "" or lon == "" or lat == "NA" or lon == "NA":
                continue

            if not validar_latitud(lat):
                lat_invalidas += 1

            if not validar_longitud(lon):
                lon_invalidas += 1

    return lat_invalidas, lon_invalidas


# -----------------------------
# EJECUCION (3H)
# -----------------------------

def ejecutar_3h():

    print("[ VALIDACION LATITUD / LONGITUD ]")
    print("-" * 40)

    # IADIZA (tab)
    lat_inv, lon_inv = validar_lat_lon(IADIZA_PATH, "\t")
    print("IADIZA - lat inválidas:", lat_inv)
    print("IADIZA - lon inválidas:", lon_inv)

    print("-" * 40)

    
    # INATURALIST (coma)
    lat_inv, lon_inv = validar_lat_lon(INATURALIST_PATH, ",")
    print("Inaturalist - lat inválidas:", lat_inv)
    print("Inaturalist - lon inválidas:", lon_inv)

    print("-" * 40)

    # XENO-CANTO (coma)
    lat_inv, lon_inv = validar_lat_lon(XENOCANTO_PATH, ",")
    print("Xeno-canto - lat inválidas:", lat_inv)
    print("Xeno-canto - lon inválidas:", lon_inv)

    print("-" * 40)

