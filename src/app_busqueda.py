import math
import datetime
import pandas as pd
import streamlit as st


# El equipo definió las siguientes columnas como las relevantes a la
# hora de mostrar los resultados de búsqueda. Las columnas contienen
# la información mínima necesaria para poder identificar cada
# observación en cada uno de los datasets.
COLUMNAS_RELEVANTES_RESULTADOS = [
    "id",
    "occurrenceID",
    "scientificName",
    "recordedBy",
    "country",
    "stateProvince",
    "locality",
    "eventDate"
]

def buscar_por_texto(df: pd.DataFrame, columna: str, texto: str) -> pd.DataFrame:
    """
    Filtra el DataFrame buscando coincidencias de 'texto' en la columna
    indicada.
    - df: DataFrame de pandas
    - columna: nombre de la columna donde buscar
    - texto: cadena a buscar (case-insensitive, subcadena)
    Retorna un DataFrame filtrado.
    """
    if columna not in df.columns:
        raise ValueError(f"La columna '{columna}' no existe en el dataset")

    # Filtrado case-insensitive, descartando nulos
    mask = df[columna].astype(str).str.contains(texto, case=False, na=False)
    return df[mask]


def agregar_columna_dataset(df: pd.DataFrame, dataset_nombre: str) -> pd.DataFrame:
    """
    Devuelve una copia del DataFrame con la columna dataset.
    Se sobreescribe para evitar arrastrar valores viejos si cambia el dataset activo.
    """
    df_salida = df.copy()
    df_salida["dataset"] = dataset_nombre
    return df_salida


def inicializar_resultados_busqueda(df: pd.DataFrame, dataset_nombre: str) -> None:
    """
    Inicializa los resultados de búsqueda en session_state.

    Si el dataset activo cambió, resetea los resultados para no arrastrar
    una búsqueda anterior de otro dataset.
    """
    if (
        "p3_resultados_busqueda" not in st.session_state
        or "p3_dataset_nombre" not in st.session_state
        or st.session_state["p3_dataset_nombre"] != dataset_nombre
    ):
        st.session_state["p3_resultados_busqueda"] = agregar_columna_dataset(
            df,
            dataset_nombre
        )
        st.session_state["p3_dataset_nombre"] = dataset_nombre


def guardar_resultados_busqueda(resultados: pd.DataFrame, dataset_nombre: str) -> pd.DataFrame:
    """
    Guarda los resultados de búsqueda/filtro en session_state y devuelve
    el DataFrame guardado.
    """
    resultados = agregar_columna_dataset(resultados, dataset_nombre)

    st.session_state["p3_resultados_busqueda"] = resultados
    st.session_state["p3_dataset_nombre"] = dataset_nombre

    return resultados


def obtener_resultados_busqueda(df_default: pd.DataFrame, dataset_nombre: str) -> pd.DataFrame:
    """
    Obtiene los resultados actualmente guardados.
    Si no existen, devuelve el dataset completo con columna dataset.
    """
    inicializar_resultados_busqueda(df_default, dataset_nombre)

    return st.session_state["p3_resultados_busqueda"].copy()


def preparar_vista_resultados(df_resultados_completos: pd.DataFrame) -> pd.DataFrame:
    """
    Prepara una vista resumida de los resultados para mostrar en pantalla.
    No debe usarse para P7, porque P7 necesita el DataFrame completo.
    """
    columnas_disponibles = [
        columna for columna in COLUMNAS_RELEVANTES_RESULTADOS
        if columna in df_resultados_completos.columns
    ]

    return df_resultados_completos[columnas_disponibles].copy()


def calcular_total_paginas(df: pd.DataFrame, tam_pagina: int) -> int:
    """
    Calcula la cantidad total de páginas.
    """
    if df.empty:
        return 1

    return max(1, math.ceil(len(df) / tam_pagina))


def paginar_dataframe(df: pd.DataFrame, pagina: int, tam_pagina: int) -> pd.DataFrame:
    """
    Devuelve la porción del DataFrame correspondiente a la página seleccionada.
    """
    inicio = (pagina - 1) * tam_pagina
    fin = inicio + tam_pagina

    return df.iloc[inicio:fin]


def construir_resumen_resultados(df_resultados_completos: pd.DataFrame) -> dict:
    """
    Construye un resumen estadístico de los resultados.
    Usa el DataFrame completo, no la vista resumida.
    """
    if df_resultados_completos.empty:
        return {
            "especies_unicas": 0,
            "paises": [],
            "provincias": [],
            "observadores": 0
        }

    especies_unicas = (
        df_resultados_completos["scientificName"].nunique()
        if "scientificName" in df_resultados_completos.columns
        else 0
    )

    paises = (
        df_resultados_completos["country"].dropna().unique().tolist()
        if "country" in df_resultados_completos.columns
        else []
    )

    provincias = (
        df_resultados_completos["stateProvince"].dropna().unique().tolist()
        if "stateProvince" in df_resultados_completos.columns
        else []
    )

    observadores = (
        df_resultados_completos["recordedBy"].nunique()
        if "recordedBy" in df_resultados_completos.columns
        else 0
    )

    return {
        "especies_unicas": especies_unicas,
        "paises": paises,
        "provincias": provincias,
        "observadores": observadores
    }


def construir_nombre_archivo_exportacion(dataset_nombre: str) -> str:
    """
    Construye el nombre del archivo de exportación.
    """
    fecha_descarga = datetime.datetime.now().strftime("%Y%m%d")
    return f"{dataset_nombre}_{fecha_descarga}.csv"


def guardar_resultados_para_p7(
    df_resultados_completos: pd.DataFrame,
    dataset_nombre: str
) -> None:
    """
    Guarda los resultados necesarios para que P7 construya el mapa y la ficha.
    """
    resultados_para_p7 = agregar_columna_dataset(
        df_resultados_completos,
        dataset_nombre
    )

    st.session_state["p7_resultados_busqueda"] = resultados_para_p7
    st.session_state["p7_dataset_nombre"] = dataset_nombre

    # Evita arrastrar un punto seleccionado de una búsqueda anterior.
    st.session_state.pop("p7_occurrence_id_seleccionado", None)