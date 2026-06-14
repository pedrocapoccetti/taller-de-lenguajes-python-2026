import streamlit as st
import sys
import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SRC = os.path.join(ROOT, "src")

if SRC not in sys.path:
    sys.path.insert(0, SRC)

from app_sidebar import (
    render_sidebar,
    DATASETS,
    PROCESSED_DATASETS_DIR
)
from app_visualizacion_graficos import (
    crear_grafico_registros_por_ubicacion,
    cantidad_categorias_ubicacion,
    crear_grafico_registros_por_anio,
    crear_grafico_distribucion_taxonomica,
    obtener_niveles_taxonomicos_disponibles,
    crear_grafico_completitud_columnas
)
from ejercicio_2_f import porcentaje_registros_nulos
from app_visualizacion_metricas import construir_tabla_comparativa_datasets


render_sidebar()

st.title("📈 Visualización")

if "dataset_df" not in st.session_state:
    st.warning("No hay ningún dataset cargado.")
    st.stop()

df = st.session_state["dataset_df"]

dataset_nombre = st.session_state.get("dataset_nombre")

if not dataset_nombre:
    st.error("No hay dataset seleccionado en el sidebar.")
    st.stop()

st.info(f"Dataset activo: {dataset_nombre}")
st.info(f"Cantidad de registros: {len(df):,} | Cantidad de columnas: {len(df.columns):,}")


#######################################################################
### SELECTOR DE VISUALIZACIÓN
#######################################################################

opcion_grafico = st.selectbox(
    "Seleccionar visualización",
    [
        "Registros por ubicación",
        "Registros por año",
        "Registros por taxonomía",
        "Registros no nulos por columna"
    ],
    key="selector_visualizacion"
)


#######################################################################
### SECCIÓN PUNTO 3.A
#######################################################################

if opcion_grafico == "Registros por ubicación":

    st.header("🌎 Registros por ubicación")

    max_categorias = cantidad_categorias_ubicacion(df)

    if max_categorias == 0:
        st.warning("No se encontraron columnas válidas de ubicación.")
    else:
        cantidad = st.slider(
            "Cantidad de categorías a mostrar",
            min_value=1,
            max_value=min(max_categorias, 30),
            value=min(max_categorias, 10)
        )

        fig, columna_usada = crear_grafico_registros_por_ubicacion(
            df,
            cantidad
        )

        if fig is None:
            st.warning("No se pudo generar el gráfico.")
        else:
            st.caption(f"Columna utilizada para agrupar: `{columna_usada}`")
            st.plotly_chart(fig, use_container_width=True)

    st.divider()


#######################################################################
### SECCIÓN PUNTO 3.B
#######################################################################

elif opcion_grafico == "Registros por año":

    st.header("📅 Registros por año")

    fig_anio, excluidos_fecha, resumen_fechas = crear_grafico_registros_por_anio(df)

    st.info(
        f"Registros excluidos por fecha faltante, inválida o futura: "
        f"{excluidos_fecha:,}"
    )

    with st.expander("Ver detalle de validación de fechas"):
        st.write(resumen_fechas)

    if fig_anio is None:
        st.warning("No se pudo generar el gráfico porque no hay fechas válidas.")
    else:
        st.plotly_chart(fig_anio, use_container_width=True)

    st.divider()


#######################################################################
### SECCIÓN PUNTO 3.C
#######################################################################

elif opcion_grafico == "Registros por taxonomía":

    st.header("🦓 Distribución por nivel taxonómico")

    niveles_disponibles = obtener_niveles_taxonomicos_disponibles(df)

    if not niveles_disponibles:
        st.warning(
            "El dataset seleccionado no tiene columnas taxonómicas disponibles "
            "para class, order o family."
        )
    else:
        nivel_elegido = st.selectbox(
            "Seleccionar nivel taxonómico",
            list(niveles_disponibles.keys())
        )

        columna_taxonomica = niveles_disponibles[nivel_elegido]

        cantidad_taxonomica = st.slider(
            "Cantidad de categorías taxonómicas a mostrar",
            min_value=1,
            max_value=30,
            value=15,
            key="slider_taxonomia"
        )

        fig_taxonomia, cantidad_sin_dato = crear_grafico_distribucion_taxonomica(
            df,
            columna_taxonomica,
            cantidad_taxonomica
        )

        st.info(
            f"Registros sin dato en `{columna_taxonomica}`: "
            f"{cantidad_sin_dato:,}"
        )

        if fig_taxonomia is None:
            st.warning("No se pudo generar el gráfico taxonómico.")
        else:
            st.plotly_chart(fig_taxonomia, use_container_width=True)

    st.divider()


#######################################################################
### SECCIÓN PUNTO 3.D
#######################################################################

elif opcion_grafico == "Registros no nulos por columna":

    st.header("🚩 Completitud por columna")

    config_dataset = DATASETS[dataset_nombre]
    ruta_dataset = PROCESSED_DATASETS_DIR / config_dataset["archivo"]

    porcentajes_nulos = porcentaje_registros_nulos(
        path_archivo=ruta_dataset,
        delimiter=config_dataset["sep"],
        encoding=config_dataset["encoding"]
    )

    fig_completitud, completitud_df = crear_grafico_completitud_columnas(
        porcentajes_nulos
    )

    st.plotly_chart(fig_completitud, use_container_width=True)

    with st.expander("Ver tabla de completitud"):
        st.dataframe(completitud_df, use_container_width=True)


#######################################################################
### SECCIÓN PUNTO 3.E
#######################################################################

st.divider()

st.header("💻 Comparativa entre datasets")

st.caption(
    "Esta tabla compara todos los datasets disponibles. "
    "Puede tardar algunos segundos porque requiere cargar y procesar cada archivo."
)

if st.button("Calcular comparativa entre datasets", key="boton_comparativa_datasets"):

    with st.spinner("Calculando comparativa entre datasets..."):
        tabla_comparativa = construir_tabla_comparativa_datasets()

    st.session_state["tabla_comparativa_datasets"] = construir_tabla_comparativa_datasets()

if "tabla_comparativa_datasets" not in st.session_state:
    st.info("Presioná el botón para calcular la comparativa.")
else:
    tabla_comparativa = st.session_state["tabla_comparativa_datasets"]

    if len(tabla_comparativa) <= 1:
        st.info("No hay más de un dataset disponible para comparar.")
    else:
        tabla_formateada = tabla_comparativa.style.format({
            "Cantidad de registros": lambda x: f"{int(x):,}".replace(",", "."),
            "% Coordenadas válidas": lambda x: f"{x:.2f}%",
            "% Fechas válidas": lambda x: f"{x:.2f}%",
            "% Campos completados": lambda x: f"{x:.2f}%"
        })

        st.dataframe(tabla_formateada, use_container_width=True)