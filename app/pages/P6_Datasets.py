import streamlit as st
import os
import sys
import pandas as pd
from datetime import datetime

SRC = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "src"))
if SRC not in sys.path:
    sys.path.insert(0, SRC)

from app_sidebar import render_sidebar
from app_visualizacion_metricas import construir_tabla_comparativa_datasets

render_sidebar()

st.title("📁 Datasets")

PROCESSED_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "processed_datasets"))

# 5.A: Tabla con todos los datasets disponibles
st.subheader("Datasets disponibles")

datasets_info = []
EXTENSIONES_VALIDAS = {".csv", ".txt"}

for archivo in os.listdir(PROCESSED_DIR):
    if not any(archivo.endswith(ext) for ext in EXTENSIONES_VALIDAS): #si no es csv o txt saltea  
        continue
    ruta = os.path.join(PROCESSED_DIR, archivo) 
    if os.path.isfile(ruta):
        tamanio_mb = os.path.getsize(ruta) / (1024 * 1024) #de b a mb
        fecha_mod = datetime.fromtimestamp(os.path.getmtime(ruta))
        datasets_info.append({
            "Nombre": archivo,
            "Tamaño (MB)": round(tamanio_mb, 2),
            "Última modificación": fecha_mod.strftime("%d/%m/%Y %H:%M:%S")
        })

df_info = pd.DataFrame(datasets_info) # lista -> diccionario 
st.dataframe(df_info, use_container_width=True)

# ============================================================
# Selector de sección
# ============================================================

st.divider()

seccion = st.selectbox(
    "Seleccioná qué información querés consultar",
    [
        "Información detallada de un dataset",
        "Comparativa entre datasets",
        "Documentación"
    ],
    key="selector_seccion_datasets"
)


# ============================================================
# 5.B - Información detallada de un dataset
# ============================================================

if seccion == "Información detallada de un dataset":

    st.subheader("📄 Información detallada")

    nombres_archivos = [d["Nombre"] for d in datasets_info]

    if not nombres_archivos:
        st.info("No hay datasets disponibles para inspeccionar.")
    else:
        archivo_seleccionado = st.selectbox(
            "Elegí un dataset para ver su detalle",
            nombres_archivos,
            key="selector_dataset_detalle"
        )

        if archivo_seleccionado:
            ruta_sel = os.path.join(PROCESSED_DIR, archivo_seleccionado)

            if "iadiza" in archivo_seleccionado.lower():
                sep = "\t"
            else:
                sep = ","

            df_sel = pd.read_csv(
                ruta_sel,
                sep=sep,
                encoding="utf-8",
                dtype=str,
                low_memory=False,
                on_bad_lines="skip"
            )

            col1, col2 = st.columns(2)

            with col1:
                st.metric(
                    "Cantidad de registros",
                    f"{len(df_sel):,}".replace(",", ".")
                )

            with col2:
                st.metric(
                    "Cantidad de columnas",
                    len(df_sel.columns)
                )

            nulos = (
                df_sel.isnull().sum()
                / len(df_sel)
                * 100
            ).round(2).reset_index()

            nulos.columns = ["Columna", "% Nulos"]

            st.markdown("#### Porcentaje de valores nulos por columna")
            st.dataframe(nulos, use_container_width=True)


# ============================================================
# 5.C - Tabla comparativa
# ============================================================

elif seccion == "Comparativa entre datasets":

    st.subheader("💻 Comparativa entre datasets")

    st.caption(
        "Esta tabla compara todos los datasets disponibles. "
        "Puede tardar algunos segundos porque requiere cargar y procesar cada archivo."
    )

    if st.button(
        "Calcular comparativa entre datasets",
        key="boton_comparativa_datasets"
    ):
        with st.spinner("Calculando comparativa entre datasets..."):
            tabla_comparativa = construir_tabla_comparativa_datasets()

        st.session_state["tabla_comparativa_datasets"] = tabla_comparativa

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

            if st.button(
                "Limpiar comparativa",
                key="limpiar_comparativa_datasets"
            ):
                st.session_state.pop("tabla_comparativa_datasets", None)
                st.rerun()


# ============================================================
# 5.D - Documentación
# ============================================================

elif seccion == "Documentación":

    st.subheader("📚 Documentación")

    DOC_DIR = os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..", "..", "documentation")
    )

    if not os.path.exists(DOC_DIR):
        st.info("No existe la carpeta de documentación.")
    else:
        docs = [
            f for f in os.listdir(DOC_DIR)
            if f.endswith(".md")
        ]

        if docs:
            doc_seleccionado = st.selectbox(
                "Elegí un documento",
                docs,
                key="selector_documentacion"
            )

            ruta_doc = os.path.join(DOC_DIR, doc_seleccionado)

            with open(ruta_doc, encoding="utf-8") as f:
                contenido = f.read()

            st.markdown(contenido)
        else:
            st.info("No hay documentos disponibles.")