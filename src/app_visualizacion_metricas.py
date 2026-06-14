import pandas as pd
from app_sidebar import DATASETS, cargar_dataset
from constants import COORDENADAS_SUDAMERICA


def obtener_columnas_coordenadas(df):
    """
    La función detecta las columnas de latitud y longitud disponibles 
    en el DataFrame.
    """
    pares_posibles = [
        ("decimalLatitude", "decimalLongitude"),
        ("latitudeDecimal", "longitudeDecimal")
    ]

    for lat_col, lon_col in pares_posibles:
        if lat_col in df.columns and lon_col in df.columns:
            return lat_col, lon_col

    return None, None


def convertir_serie_a_float(serie):
    """
    Convierte una Serie a numérica.
    Soporta coma decimal.
    Los valores no convertibles pasan a NaN.
    """
    return pd.to_numeric(
        serie.astype(str).str.strip().str.replace(",", ".", regex=False),
        errors="coerce"
    )


def porcentaje_coordenadas_validas(df):
    """
    La función recibe un DataFrame y calcula el porcentaje de registros
    con coordenadas válidas 
    usando pandas.

    Un registro tiene coordenadas válidas si son válidos ambos campos:
    - latitud
    - longitud
    
    Además, se considera válida si se encuentra dentro de las
    coordenadas de Sudamérica.
    """
    if df.empty:
        return 0

    lat_col, lon_col = obtener_columnas_coordenadas(df)

    if lat_col is None or lon_col is None:
        return 0

    latitudes = convertir_serie_a_float(df[lat_col])
    longitudes = convertir_serie_a_float(df[lon_col])

    mascara_validas = (
        latitudes.between(
            COORDENADAS_SUDAMERICA["LAT_MIN_SA"],
            COORDENADAS_SUDAMERICA["LAT_MAX_SA"]
        )
        &
        longitudes.between(
            COORDENADAS_SUDAMERICA["LON_MIN_SA"],
            COORDENADAS_SUDAMERICA["LON_MAX_SA"]
        )
    )

    return mascara_validas.mean() * 100


def porcentaje_fechas_validas(df, columna_fecha="eventDate"):
    """
    La función recibe un DataFrame y una columna de fecha, seteada como
    'eventDate' por default.
    
    Calcula el porcentaje de registros con fecha válida usando pandas.

    Criterios:
    - La fecha debe poder parsearse.
    - La fecha debe ser válida.
    - La fecha no debe ser futura.
    """
    if df.empty or columna_fecha not in df.columns:
        return 0

    serie = df[columna_fecha].fillna("").astype(str).str.strip()

    # Vacíos explícitos.
    mascara_no_vacia = serie != ""

    fechas = pd.to_datetime(
        serie,
        errors="coerce",
        utc=True,
        dayfirst=True,
        format="mixed"
    )

    ahora = pd.Timestamp.now(tz="UTC")

    mascara_validas = (
        mascara_no_vacia
        & fechas.notna()
        & (fechas.dt.year >= 1900)
        & (fechas <= ahora)
    )

    return mascara_validas.mean() * 100


def porcentaje_campos_completados_promedio(df):
    """
    La función recibe un DataFrame y calcula el porcentaje promedio de
    campos completados usando pandas.

    Considera nulo los valores NaN, cadenas vacías y cadenas compuestas
    sólo por espacios.
    """
    if df.empty:
        return 0

    df_texto = df.astype("string")

    mascara_completos = (
        df_texto.notna()
        & (df_texto.apply(lambda col: col.str.strip()) != "")
    )

    return mascara_completos.mean().mean() * 100


def construir_tabla_comparativa_datasets():
    """
    La función construye la tabla comparativa del ejercicio 3.E.

    Columnas:
    - Dataset
    - Cantidad de registros
    - % coordenadas válidas
    - % fechas válidas
    - % campos completados promedio
    """
    filas = []

    for nombre_dataset in DATASETS:
        df = cargar_dataset(nombre_dataset)

        filas.append({
            "Dataset": nombre_dataset,
            "Cantidad de registros": len(df),
            "% Coordenadas válidas": round(
                porcentaje_coordenadas_validas(df),
                2
            ),
            "% Fechas válidas": round(
                porcentaje_fechas_validas(df),
                2
            ),
            "% Campos completados": round(
                porcentaje_campos_completados_promedio(df),
                2
            )
        })

    return pd.DataFrame(filas)