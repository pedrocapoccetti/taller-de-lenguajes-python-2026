import pandas as pd
import os
import sys

SRC = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "src"))
if SRC not in sys.path:
    sys.path.insert(0, SRC)

from app_visualizacion_metricas import obtener_columnas_coordenadas
from constants import COORDENADAS_SUDAMERICA


#######################################################################
### FUNCIONES PUNTO 6.B
#######################################################################

def convertir_a_float(valor):
    """
    Convierte un valor a float.
    Si no puede convertirlo, devuelve None.
    """
    if pd.isna(valor):
        return None

    try:
        return float(str(valor).strip().replace(",", "."))
    except ValueError:
        return None


def coordenada_valida(latitud, longitud):
    """
    Valida coordenadas dentro del rango definido para Sudamérica.
    """
    lat = convertir_a_float(latitud)
    lon = convertir_a_float(longitud)

    if lat is None or lon is None:
        return False

    return (
        COORDENADAS_SUDAMERICA["LAT_MIN_SA"] <= lat <= COORDENADAS_SUDAMERICA["LAT_MAX_SA"]
        and
        COORDENADAS_SUDAMERICA["LON_MIN_SA"] <= lon <= COORDENADAS_SUDAMERICA["LON_MAX_SA"]
    )


def filtrar_registros_con_coordenadas_validas(df):
    """
    La función recibe un DataFrame y devuelve:
    - DataFrame con coordenadas válidas.
    - cantidad de registros excluidos.
    """
    df = df.copy()

    # Por seguridad, limpiamos espacios accidentales en los nombres de
    # columnas.
    df.columns = df.columns.str.strip()

    lat_col, lon_col = obtener_columnas_coordenadas(df)

    if lat_col is None or lon_col is None:
        return df.iloc[0:0].copy(), len(df)

    mascara = df.apply(
        lambda fila: coordenada_valida(
            fila[lat_col],
            fila[lon_col]
        ),
        axis=1
    )

    df_validos = df[mascara].copy()
    excluidos = len(df) - len(df_validos)

    df_validos[lat_col] = df_validos[lat_col].apply(convertir_a_float)
    df_validos[lon_col] = df_validos[lon_col].apply(convertir_a_float)

    return df_validos, excluidos


#######################################################################
### FUNCIONES PUNTO 6.C
#######################################################################

def obtener_valor_ficha(fila, columna, valor_default="Sin dato"):
    """
    La función recibe una fila, una columna y un valor, seteado por 
    default en 'Sin dato'.

    Si la columna no existe, el valor es nulo o está vacío, devuelve 
    valor_default.

    Si la columna existe, lo devuelve para mostrarlo en la ficha.
    """

    if columna not in fila.index:
        return valor_default

    valor = fila[columna]

    if pd.isna(valor):
        return valor_default

    valor = str(valor).strip()

    if valor == "":
        return valor_default

    return valor_default if valor.lower() == "nan" else valor


def construir_ficha_ocurrencia(fila):
    """
    La función recibe una fila de datos y construye una tabla estilo 
    ficha con la información principa de la ocurrencia seleccionada.
    """

    datos_ficha = pd.DataFrame({
        "Campo": [
            "Dataset",
            "Occurrence ID",
            "Nombre científico",
            "Clase",
            "Orden",
            "Familia",
            "País",
            "Provincia / Estado",
            "Localidad",
            "Fecha",
            "Institución"
        ],
        "Valor": [
            obtener_valor_ficha(fila, "dataset"),
            obtener_valor_ficha(fila, "occurrenceID"),
            obtener_valor_ficha(fila, "scientificName"),
            obtener_valor_ficha(fila, "class"),
            obtener_valor_ficha(fila, "order"),
            obtener_valor_ficha(fila, "family"),
            obtener_valor_ficha(fila, "country"),
            obtener_valor_ficha(fila, "stateProvince"),
            obtener_valor_ficha(fila, "locality"),
            obtener_valor_ficha(fila, "eventDate"),
            obtener_valor_ficha(fila, "institutionCode")
        ]
    })

    return datos_ficha


def obtener_fila_por_occurrence_id(df, occurrence_id):
    """
    La función recibe un DataFrame y un 'occurrence_id' como id.
    
    Busca y devuelve la fila correspondiente al occurrenceID.
    """

    df = df.copy()
    df["occurrenceID"] = df["occurrenceID"].astype(str)

    fila = df[
        df["occurrenceID"] == str(occurrence_id)
    ]

    if fila.empty:
        return None

    return fila.iloc[0]