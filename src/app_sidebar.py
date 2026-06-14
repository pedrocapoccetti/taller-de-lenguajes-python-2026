import os
from pathlib import Path
import streamlit as st
import pandas as pd
from datetime import datetime

ROOT = Path(__file__).resolve().parent.parent
PROCESSED_DATASETS_DIR = ROOT / "processed_datasets"

DATASETS = {
    "IADIZA": {
        "archivo": "occurrence.iadiza.txt",
        "sep": "\t",
        "encoding": "utf-8"
    },
    "iNaturalist": {
        "archivo": "observations.inaturalist.csv",
        "sep": ",",
        "encoding": "utf-8"
    },
    "Xeno-canto": {
        "archivo": "occurrence.xeno-canto.txt",
        "sep": ",",
        "encoding": "utf-8"
    }
}

@st.cache_data
def cargar_dataset(nombre: str) -> pd.DataFrame:
    config = DATASETS[nombre]
    ruta = PROCESSED_DATASETS_DIR / config["archivo"]

    if not ruta.exists():
        raise FileNotFoundError(
            f"No se encontró el archivo:\n{ruta}\n\n"
            f"Archivo app_sidebar usado:\n{Path(__file__).resolve()}\n\n"
            f"ROOT calculado:\n{ROOT}\n\n"
            f"Carpeta processed_datasets esperada:\n{PROCESSED_DATASETS_DIR}"
        )

    return pd.read_csv(
        ruta,
        sep=config["sep"],
        encoding=config["encoding"],
        dtype=str,
        low_memory=False
    )

def render_sidebar():
    st.sidebar.markdown("---")
    st.sidebar.markdown("### 📊 Dataset activo")
    nombres_datasets = list(DATASETS.keys())

    if "dataset_nombre" not in st.session_state:
        st.session_state["dataset_nombre"] = nombres_datasets[0]
    if "sidebar_seleccion" not in st.session_state:
        st.session_state["sidebar_seleccion"] = st.session_state["dataset_nombre"]
    if st.session_state["dataset_nombre"] not in nombres_datasets:
        st.session_state["dataset_nombre"] = nombres_datasets[0]
        st.session_state["sidebar_seleccion"] = nombres_datasets[0]

    indice_actual = nombres_datasets.index(st.session_state["dataset_nombre"])

    seleccion = st.sidebar.selectbox(
        "Elegí un dataset",
        nombres_datasets,
        index=indice_actual,
        key="sidebar_seleccion"
    )

    if seleccion != st.session_state["dataset_nombre"]:
        st.session_state["dataset_nombre"] = seleccion
        st.session_state.pop("p7_occurrence_id_seleccionado", None)

    if (
        "dataset_df" not in st.session_state
        or "dataset_df_nombre" not in st.session_state
        or st.session_state["dataset_df_nombre"] != st.session_state["dataset_nombre"]
    ):
        df = cargar_dataset(st.session_state["dataset_nombre"])
        st.session_state["dataset_df"] = df
        st.session_state["dataset_df_nombre"] = st.session_state["dataset_nombre"]
        st.session_state["dataset_fecha"] = datetime.now()

    st.sidebar.markdown(f"**Nombre:** {st.session_state['dataset_nombre']}")
    st.sidebar.markdown(f"**Registros:** {len(st.session_state['dataset_df']):,}")
    st.sidebar.markdown(f"**Cargado:** {st.session_state['dataset_fecha'].strftime('%d/%m/%Y %H:%M:%S')}")