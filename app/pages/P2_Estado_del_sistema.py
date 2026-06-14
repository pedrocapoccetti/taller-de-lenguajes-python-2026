import streamlit as st
import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), "..", "..", "src"))

from app_sidebar import render_sidebar
from app_estado_logs import(
    leer_logs,
    filtrar_logs,
    calcular_metricas_operaciones,
    OPERACIONES
)

render_sidebar()

st.title("📊 Estado del sistema")
st.markdown("### Operaciones registradas")

df_logs = leer_logs()

if df_logs.empty:
    st.info("No hay operaciones registradas todavía.")
else:
    # ---------------------------
    # Filtros
    # ---------------------------
    col1, col2 = st.columns(2)

    with col1:
        tipo = st.selectbox(
            "Filtrar por operación",
            ["Todas"] + OPERACIONES
        )

    with col2:
        fechas = st.date_input(
            "Rango de fechas",
            []
        )

    df_filtrado = filtrar_logs(
        df_logs,
        tipo=tipo,
        fechas=fechas
    )

    # ---------------------------
    # Métricas
    # ---------------------------
    
    st.markdown("### Métricas")

    metricas = calcular_metricas_operaciones(df_logs)

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("INSERT", metricas["INSERT"])
    c2.metric("UPDATE", metricas["UPDATE"])
    c3.metric("DELETE", metricas["DELETE"])
    c4.metric("ERROR", metricas["ERROR"])

    # ---------------------------
    # Tabla
    # ---------------------------

    st.markdown("### Log filtrado")

    if df_filtrado.empty:
        st.info("No hay registros que coincidan con los filtros seleccionados.")
    else:
        st.dataframe(
            df_filtrado,
            use_container_width=True
        )