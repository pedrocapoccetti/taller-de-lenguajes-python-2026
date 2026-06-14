import pandas as pd
import plotly.express as px

from ejercicio_3_c import clasificar_fecha, intentar_parsear_fecha

#######################################################################
### FUNCIONES PUNTO 3.A
#######################################################################

def elegir_columna_ubicacion(df):
    """
    La función recibe un DataFrame y determina qué columna usar para el
    gráfico de ubicación.

    Regla del ejercicio:
    - Si hay más de un country, usa country.
    - Si hay un solo country, usa stateProvince.
    - Si no está disponible stateProvince, usa locality.
    """

    if "country" in df.columns:
        cantidad_paises = df["country"].dropna().nunique()

        if cantidad_paises > 1:
            return "country"

    if "stateProvince" in df.columns:
        cantidad_provincias = df["stateProvince"].dropna().nunique()

        if cantidad_provincias > 0:
            return "stateProvince"

    if "locality" in df.columns:
        cantidad_localidades = df["locality"].dropna().nunique()

        if cantidad_localidades > 0:
            return "locality"

    return None


def obtener_conteo_por_ubicacion(df, cantidad):
    """
    La función recibe un DataFrame y una cantidad y genera una tabla con
    la cantidad de registros 
    por ubicación.

    Retorna:
    - DataFrame con columnas [ubicacion, cantidad]
    - nombre de la columna utilizada
    """

    columna = elegir_columna_ubicacion(df)

    if columna is None:
        return None, None

    conteo = (
        df[columna]
        .fillna("Sin dato")
        .value_counts()
        .head(cantidad)
        .reset_index()
    )

    conteo.columns = [columna, "cantidad"]

    return conteo, columna


def crear_grafico_registros_por_ubicacion(df,cantidad):
    """
    La función recibe un DataFrame y una cantidad.

    Crea el gráfico de barras del ejercicio 3.A.
    """

    conteo, columna = obtener_conteo_por_ubicacion(df, cantidad)

    if conteo is None or columna is None:
        return None, None

    fig = px.bar(
        conteo,
        x=columna,
        y="cantidad",
        title=f"Cantidad de registros por {columna}",
        labels={
            columna: columna,
            "cantidad": "Cantidad de registros"
        }
    )

    return fig, columna


def cantidad_categorias_ubicacion(df):
    """
    La función recibe un DataFrame y devuelve la cantidad de categorías
    disponibles para la columna
    de ubicación elegida.

    Sirve para definir el máximo del slider.
    """

    columna = elegir_columna_ubicacion(df)

    if columna is None:
        return 0

    return df[columna].fillna("Sin dato").nunique()


#######################################################################
### FUNCIONES PUNTO 3.B
#######################################################################

def clasificar_fecha_desde_dataframe(valor):
    """
    La función adapta clasificar_fecha() para valores provenientes de 
    pandas.

    Pandas puede representar valores faltantes como NaN,
    no sólo como ''.
    """
    if pd.isna(valor):
        return "Fecha faltante"

    return clasificar_fecha(str(valor))


def parsear_fecha_desde_dataframe(valor):
    """
    La función adapta intentar_parsear_fecha() para valores 
    provenientes de pandas.
    """
    if pd.isna(valor):
        return None

    return intentar_parsear_fecha(str(valor))


def crear_grafico_registros_por_anio(df):
    """
    La función recibe un DataFrame de pandas y crea un gráfico de 
    líneas con la cantidad de registros por año, usando la columna
    eventDate.

    Retorna:
    - fig
    - cantidad de registros excluidos
    - resumen de clasificación de fechas
    """

    columna_fecha = "eventDate"

    if columna_fecha not in df.columns:
        resumen = {
            "Fecha faltante": len(df),
            "Fecha con formato inválido": 0,
            "Fecha futura": 0,
            "Fecha válida": 0
        }

        return None, len(df), resumen

    df_fechas = df.copy()

    df_fechas["clasificacion_fecha"] = df_fechas[columna_fecha].apply(
        clasificar_fecha_desde_dataframe
    )

    df_fechas["fecha_parseada"] = df_fechas[columna_fecha].apply(
        parsear_fecha_desde_dataframe
    )

    df_validas = df_fechas[
        df_fechas["clasificacion_fecha"] == "Fecha válida"
    ].copy()

    cantidad_excluidos = len(df_fechas) - len(df_validas)

    resumen = (
        df_fechas["clasificacion_fecha"]
        .value_counts()
        .to_dict()
    )

    if df_validas.empty:
        return None, cantidad_excluidos, resumen

    df_validas["año"] = df_validas["fecha_parseada"].apply(
        lambda fecha: fecha.year
    )

    conteo = (
        df_validas["año"]
        .value_counts()
        .sort_index()
        .reset_index()
    )

    conteo.columns = ["anio", "cantidad"]

    fig = px.line(
        conteo,
        x="anio",
        y="cantidad",
        markers=True,
        title="Cantidad de registros por año",
        labels={
            "año": "Año",
            "cantidad": "Cantidad de registros"
        }
    )

    return fig, cantidad_excluidos, resumen


#######################################################################
### FUNCIONES PUNTO 3.C
#######################################################################

def obtener_niveles_taxonomicos_disponibles(df):
    """
    La función recibe un DataFrame y devuelve los niveles taxonómicos 
    disponibles en el dataset.

    Retorna un diccionario con etiqueta visible y nombre de columna.
    """

    niveles = {
        "Clase": "class",
        "Orden": "order",
        "Familia": "family"
    }

    disponibles = {}

    for etiqueta, columna in niveles.items():
        if columna in df.columns:
            disponibles[etiqueta] = columna

    return disponibles


def crear_grafico_distribucion_taxonomica(df, columna_taxonomica, 
                                          cantidad = 15):
    """
    La función crea un gráfico de barras con la distribución de 
    registros por nivel taxonómico.
    
    Recibe:
    - df: DataFrame del dataset seleccionado.
    - columna_taxonomica: columna a usar. Ej: class, order, family.
    - cantidad: cantidad máxima de categorías a mostrar.

    Retorna:
    - fig: gráfico de Plotly o None.
    - cantidad_sin_dato: cantidad de registros sin valor en la columna.
    """

    if columna_taxonomica not in df.columns:
        return None, 0

    cantidad_sin_dato = df[columna_taxonomica].isna().sum()

    conteo = (
        df[columna_taxonomica]
        .fillna("Sin dato")
        .value_counts()
        .head(cantidad)
        .reset_index()
    )

    conteo.columns = [columna_taxonomica, "cantidad"]

    fig = px.bar(
        conteo,
        x=columna_taxonomica,
        y="cantidad",
        title=f"Distribución de registros por {columna_taxonomica}",
        labels={
            columna_taxonomica: columna_taxonomica,
            "cantidad": "Cantidad de registros"
        }
    )

    return fig, cantidad_sin_dato


#######################################################################
### FUNCIONES PUNTO 3.D
#######################################################################

def crear_grafico_completitud_columnas(porcentajes_nulos: dict):
    """
    La función recibe un diccionario (generado con la función 
    'porcentaje_registros_nulos') y crea un gráfico de barras 
    horizontales con el porcentaje de registros no nulos por columna, 
    ordenado de mayor a menor completitud.

    Parámetro:
    - porcentajes_nulos: diccionario {columna: porcentaje_nulos}

    Retorna:
    - fig: gráfico de Plotly
    - completitud_df: DataFrame usado para graficar
    """

    completitud_df = pd.DataFrame([
        {
            "Columna": columna,
            "Porcentaje no nulo": 100 - porcentaje_nulo
        }
        for columna, porcentaje_nulo in porcentajes_nulos.items()
    ])

    completitud_df = completitud_df.sort_values(
        "Porcentaje no nulo",
        ascending=False
    )

    fig = px.bar(
        completitud_df,
        x="Porcentaje no nulo",
        y="Columna",
        orientation="h",
        title="Porcentaje de registros no nulos por columna",
        labels={
            "Porcentaje no nulo": "% de registros no nulos",
            "columna": "Columna"
        }
    )

    fig.update_layout(
        yaxis={"categoryorder": "total ascending"},
        xaxis_range=[0, 100]
    )

    return fig, completitud_df