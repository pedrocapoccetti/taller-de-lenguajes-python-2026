import streamlit as st
import pandas as pd
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SRC = os.path.join(ROOT, "src")

if SRC not in sys.path:
    sys.path.append(SRC)

from app_sidebar import render_sidebar
from app_busqueda import(
    buscar_por_texto,
    guardar_resultados_busqueda,
    preparar_vista_resultados,
    calcular_total_paginas,
    paginar_dataframe,
    construir_resumen_resultados,
    construir_nombre_archivo_exportacion,
    guardar_resultados_para_p7
)
from app_busqueda_filtros import aplicar_filtros


render_sidebar()

st.title("🔍 Búsqueda")

dataset_nombre = st.session_state.get("dataset_nombre")

if not dataset_nombre:
    st.error("No hay dataset seleccionado en el sidebar.")
    st.stop()

st.info(f"Dataset activo: {dataset_nombre}")

if "dataset_df" not in st.session_state:
    st.warning("No hay dataset seleccionado. Por favor, elige uno en el menú lateral.")
    st.stop()

df = st.session_state["dataset_df"]
dataset_nombre = st.session_state.get("dataset_nombre", "dataset")


# ============================================================
# Inicialización controlada de resultados
# ============================================================

if (
    "p3_dataset_nombre" not in st.session_state
    or st.session_state["p3_dataset_nombre"] != dataset_nombre
):
    st.session_state["p3_dataset_nombre"] = dataset_nombre
    st.session_state["p3_resultados_busqueda"] = pd.DataFrame()
    st.session_state["p3_busqueda_realizada"] = False


# ============================================================
# EJERCICIO 2.A - Búsqueda por texto libre
# ============================================================

st.subheader("Búsqueda por texto libre")

st.caption(
    "Buscá coincidencias dentro de una columna del dataset seleccionado. "
    "Los resultados aparecerán debajo."
)

columna = st.selectbox(
    "Seleccionar columna",
    df.columns,
    key="p3_columna_texto"
)

texto = st.text_input(
    "Texto a buscar",
    key="p3_texto_busqueda"
)

if st.button("Buscar texto", key="p3_boton_buscar_texto"):
    if texto.strip() == "":
        st.warning("Ingresá un texto para buscar.")
    else:
        try:
            resultados = buscar_por_texto(df, columna, texto)

            resultados = guardar_resultados_busqueda(
                resultados,
                dataset_nombre
            )

            st.session_state["p3_busqueda_realizada"] = True

            st.success(f"Se encontraron {len(resultados):,} registros.".replace(",", "."))

        except ValueError as e:
            st.error(str(e))


# ============================================================
#    EJERCICIO 2.B - Filtros combinados
# ============================================================

with st.expander("Filtros avanzados"):
    st.caption(
        "Usá estos filtros para acotar la búsqueda por especie, observador, "
        "ubicación o rango de fechas."
    )

    nombres_cientificos = []
    if "scientificName" in df.columns:
        nombres_cientificos = st.multiselect(
            "Nombre científico",
            sorted(df["scientificName"].dropna().unique()),
            key="p3_filtro_scientific_name"
        )

    observador = ""
    if "recordedBy" in df.columns:
        observador = st.text_input(
            "Observador",
            key="p3_filtro_observador"
        )

    paises = []
    if "country" in df.columns:
        paises = st.multiselect(
            "País",
            sorted(df["country"].dropna().unique()),
            key="p3_filtro_pais"
        )

    provincias = []
    if "stateProvince" in df.columns:
        provincias = st.multiselect(
            "Provincia",
            sorted(df["stateProvince"].dropna().unique()),
            key="p3_filtro_provincia"
        )

    col_fecha_1, col_fecha_2 = st.columns(2)

    with col_fecha_1:
        fecha_inicio = st.date_input(
            "Fecha inicio",
            value=None,
            key="p3_fecha_inicio"
        )

    with col_fecha_2:
        fecha_fin = st.date_input(
            "Fecha fin",
            value=None,
            key="p3_fecha_fin"
        )

    if st.button("Aplicar filtros avanzados", key="p3_boton_filtros"):
        resultados = aplicar_filtros(
            df,
            nombres_cientificos=nombres_cientificos,
            observador=observador,
            paises=paises,
            provincias=provincias,
            fecha_inicio=fecha_inicio,
            fecha_fin=fecha_fin
        )

        resultados = guardar_resultados_busqueda(
            resultados,
            dataset_nombre
        )

        st.session_state["p3_busqueda_realizada"] = True

        st.success(f"Se encontraron {len(resultados):,} registros.".replace(",", "."))


# ============================================================
# EJERCICIO 2.C - Visualización de resultados
# ============================================================

st.divider()
st.subheader("Resultados")

busqueda_realizada = st.session_state.get("p3_busqueda_realizada", False)

if not busqueda_realizada:
    st.info("Realizá una búsqueda por texto o aplicá filtros avanzados para ver resultados.")
    df_resultados_completos = pd.DataFrame()
    df_resultados = pd.DataFrame()
else:
    df_resultados_completos = st.session_state.get(
        "p3_resultados_busqueda",
        pd.DataFrame()
    )

    df_resultados = preparar_vista_resultados(df_resultados_completos)

    if df_resultados.empty:
        st.warning("La búsqueda no devolvió resultados.")
    else:
        st.write(
            f"Cantidad de registros encontrados: "
            f"{len(df_resultados):,}".replace(",", ".")
        )

        col_paginacion_1, col_paginacion_2 = st.columns([1, 1])

        with col_paginacion_1:
            tam_pagina = st.selectbox(
                "Registros por página",
                [10, 20, 50],
                index=0,
                key="p3_tam_pagina"
            )

        total_paginas = calcular_total_paginas(
            df_resultados,
            tam_pagina
        )

        with col_paginacion_2:
            pagina = st.number_input(
                "Página",
                min_value=1,
                max_value=total_paginas,
                value=1,
                key="p3_pagina"
            )

        df_paginado = paginar_dataframe(
            df_resultados,
            pagina,
            tam_pagina
        )

        # Modificamos el código para que la página muestre el detalle
        # del registro seleccionado en la tabla
        evento_tabla = st.dataframe(
            df_paginado,
            use_container_width=True,
            on_select="rerun",
            selection_mode="single-row",
            key="p3_tabla_resultados"
        )

        filas_seleccionadas = evento_tabla.selection.rows

        st.markdown("### Detalle del registro seleccionado")

        if not filas_seleccionadas:
            st.info("Seleccioná una fila de la tabla para ver su detalle.")
        else:
            posicion_seleccionada = filas_seleccionadas[0]

            fila_resumida = df_paginado.iloc[posicion_seleccionada]

            if "occurrenceID" in fila_resumida.index and "occurrenceID" in df_resultados_completos.columns:
                occurrence_id = fila_resumida["occurrenceID"]

                fila_completa = df_resultados_completos[
                    df_resultados_completos["occurrenceID"].astype(str) == str(occurrence_id)
                ]

                if not fila_completa.empty:
                    st.json(fila_completa.iloc[0].to_dict())
                else:
                    st.json(fila_resumida.to_dict())

            elif "id" in fila_resumida.index and "id" in df_resultados_completos.columns:
                id_registro = fila_resumida["id"]

                fila_completa = df_resultados_completos[
                    df_resultados_completos["id"].astype(str) == str(id_registro)
                ]

                if not fila_completa.empty:
                    st.json(fila_completa.iloc[0].to_dict())
                else:
                    st.json(fila_resumida.to_dict())

            else:
                st.json(fila_resumida.to_dict())


# ============================================================
# Acciones disponibles solo si hay resultados (6.A y 2.D)
# ============================================================

if busqueda_realizada and not df_resultados_completos.empty:
    st.divider()
    st.subheader("Acciones sobre resultados")

    if st.button("🗺️ Ver ficha", key="p3_ver_ficha"):
        guardar_resultados_para_p7(
            df_resultados_completos,
            dataset_nombre
        )

        st.switch_page("pages/P7_Ficha_de_datos.py")

    nombre_archivo = construir_nombre_archivo_exportacion(
        dataset_nombre
    )

    st.download_button(
        label="📥 Exportar resultados",
        data=df_resultados_completos.to_csv(index=False).encode("utf-8"),
        file_name=nombre_archivo,
        mime="text/csv",
        key="p3_exportar_resultados"
    )


# ============================================================
# EJERCICIO 2.E - Resumen estadístico
# ============================================================

st.subheader("Resumen estadístico")

if df_resultados_completos.empty:
    st.info("No hay resultados para mostrar en el resumen.")
else:
    resumen = construir_resumen_resultados(
        df_resultados_completos
    )

    st.write(f"**Cantidad de especies únicas:** {resumen['especies_unicas']}")

    st.write(
        "**Países representados:** "
        f"{', '.join(resumen['paises']) if resumen['paises'] else 'Ninguno'}"
    )

    st.write(
        "**Provincias representadas:** "
        f"{', '.join(resumen['provincias']) if resumen['provincias'] else 'Ninguna'}"
    )

    st.write(f"**Cantidad de observadores:** {resumen['observadores']}")