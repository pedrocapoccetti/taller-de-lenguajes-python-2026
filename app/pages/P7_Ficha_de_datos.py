import streamlit as st
import sys
import os
from streamlit_folium import st_folium
import folium

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SRC = os.path.join(ROOT, "src")

if SRC not in sys.path:
    sys.path.insert(0, SRC)

from app_ficha_mapa import(
    obtener_valor_ficha,
    filtrar_registros_con_coordenadas_validas,
    construir_ficha_ocurrencia,
    obtener_fila_por_occurrence_id
) 
from app_ficha_multimedia import(
    obtener_multimedia,
    armar_caption_multimedia
)
from app_visualizacion_metricas import obtener_columnas_coordenadas


#######################################################################
### SECCIÓN PUNTO 6.B
#######################################################################

st.title("🗺️ Mapa interactivo")

st.markdown("""
Esta página muestra las ocurrencias seleccionadas en la búsqueda.
""")

if "p7_resultados_busqueda" not in st.session_state:
    st.warning(
        "No hay resultados de búsqueda para mostrar. "
        "Volvé a la página de búsqueda, aplicá una búsqueda o filtro, "
        "y luego presioná 'Ver ficha'."
    )

    if st.button("Ir a búsqueda"):
        st.switch_page("pages/P3_Busqueda.py")

    st.stop()

df_resultados_p3 = st.session_state["p7_resultados_busqueda"].copy()

if df_resultados_p3.empty:
    st.warning(
        "La búsqueda no devolvió registros. "
        "No hay ocurrencias para mostrar en el mapa."
    )
    st.stop()

dataset_nombre = st.session_state.get(
    "p7_dataset_nombre",
    st.session_state.get("dataset_nombre", "")
)

if "dataset" not in df_resultados_p3.columns:
    df_resultados_p3["dataset"] = dataset_nombre

# Si no existe occurrenceID, usamos id como identificador técnico para el click del mapa.
if "occurrenceID" not in df_resultados_p3.columns and "id" in df_resultados_p3.columns:
    df_resultados_p3["occurrenceID"] = df_resultados_p3["id"].astype(str)

df_mapa, excluidos = filtrar_registros_con_coordenadas_validas(df_resultados_p3)

lat_col, lon_col = obtener_columnas_coordenadas(df_mapa)

st.info(f"Registros excluidos del mapa por coordenadas inválidas o nulas: {excluidos}")

if df_mapa.empty:
    st.warning("No hay registros con coordenadas válidas para mostrar en el mapa.")
    st.stop()

criterios_color = [
    columna for columna in [
        "kingdom","phylum","class","order","family","genus"
        ]
    if columna in df_mapa.columns
]

criterio_color = st.selectbox(
    "Colorear puntos por",
    criterios_color
)

centro_lat = df_mapa[lat_col].mean()
centro_lon = df_mapa[lon_col].mean()

mapa = folium.Map(
    location=[centro_lat, centro_lon],
    zoom_start=4,
)

# Agregamos una capa oficial de IGN, para evitar la referencia a "Falkland Islands"
folium.TileLayer(
    tiles="https://wms.ign.gob.ar/geoserver/gwc/service/tms/1.0.0/mapabase_gris@EPSG%3A3857@png/{z}/{x}/{-y}.png",
    attr="Instituto Geográfico Nacional - Argenmap",
    name="Argenmap IGN",
    min_zoom=3,
    max_zoom=18,
    overlay=False,
    control=True
).add_to(mapa)

colores = [
    "red", "blue", "green", "purple", "orange",
    "darkred", "darkblue", "darkgreen", "cadetblue",
    "black", "gray"
]

categorias = df_mapa[criterio_color].fillna("Sin dato").unique()

color_por_categoria = {
    categoria: colores[i % len(colores)]
    for i, categoria in enumerate(categorias)
}

for index, fila in df_mapa.iterrows():
    occurrence_id = fila.get("occurrenceID", "Sin ID")
    nombre = fila.get("scientificName", "Sin nombre científico")
    categoria = fila.get(criterio_color, "Sin dato")

    popup = f"""
    <b>Occurrence ID:</b> {occurrence_id}<br>
    <b>Especie:</b> {nombre}<br>
    <b>Fecha:</b> {fila.get("eventDate", "Sin dato")}<br>
    <b>Localidad:</b> {fila.get("locality", "Sin dato")}
    """

    folium.CircleMarker(
        location=[fila[lat_col], fila[lon_col]],
        radius=6,
        color=color_por_categoria.get(categoria, "gray"),
        fill=True,
        fill_opacity=0.75,
        popup=folium.Popup(popup, max_width=300),
        tooltip=str(occurrence_id)
    ).add_to(mapa)

resultado_mapa = st_folium(
    mapa,
    width=1000,
    height=600,
    key="mapa_p7",
    # Agregamos la siguiente línea para poder capturar el punto seleccionado
    returned_objects=["last_object_clicked_tooltip"]
)

# Capturamos el último punto seleccionado del mapa
occurrence_id_click = resultado_mapa.get("last_object_clicked_tooltip")

if occurrence_id_click is not None:
    st.session_state["p7_occurrence_id_seleccionado"] = str(occurrence_id_click)

#######################################################################
### SECCIÓN PUNTO 6.C
#######################################################################

st.divider()

st.header("📋 Ficha de la ocurrencia")

if "occurrenceID" not in df_mapa.columns:
    st.warning("No se encontró la columna occurrenceID en el dataset.")
    st.stop()

df_mapa["occurrenceID"] = df_mapa["occurrenceID"].astype(str)

ids = df_mapa["occurrenceID"].dropna().unique().tolist()

if not ids:
    st.warning("No hay occurrenceID disponibles para construir la ficha.")
    st.stop()

if "p7_occurrence_id_seleccionado" not in st.session_state:
    st.info("Seleccioná un punto en el mapa para ver su ficha.")
    st.stop()

occurrence_id_seleccionado = st.session_state["p7_occurrence_id_seleccionado"]

if occurrence_id_seleccionado not in ids:
    st.warning("La ocurrencia seleccionada no se encuentra en los datos del mapa.")
    st.stop()

fila_seleccionada = obtener_fila_por_occurrence_id(
    df_mapa,
    occurrence_id_seleccionado
)

if fila_seleccionada is None:
    st.warning("No se encontró la ocurrencia seleccionada.")
    st.stop()

ficha = construir_ficha_ocurrencia(fila_seleccionada)

st.table(ficha)


#######################################################################
### SECCIÓN PUNTO 6.D
#######################################################################

st.divider()

st.header("Multimedia asociada")

if "id" not in fila_seleccionada.index:
    st.warning(
        "No se encontró la columna `id` en la ocurrencia seleccionada. "
        "No es posible cruzar con el archivo multimedia."
    )
else:
    nombre_dataset = obtener_valor_ficha(
        fila_seleccionada,
        "dataset",
        valor_default=""
    )

    id_core = obtener_valor_ficha(
        fila_seleccionada,
        "id",
        valor_default=""
    )

    if nombre_dataset == "" or id_core == "":
        st.info(
            "La ocurrencia seleccionada no tiene dataset o id disponible "
            "para buscar multimedia asociada."
        )
    else:
        recursos_multimedia = obtener_multimedia(
            nombre_dataset=nombre_dataset,
            id_core=id_core
        )

        if not recursos_multimedia:
            st.info("No se encontró multimedia asociada para esta ocurrencia.")
        else:
            st.caption(
                f"Recursos encontrados: {len(recursos_multimedia)}"
            )

            for i, recurso in enumerate(recursos_multimedia, start=1):
                tipo = recurso.get("tipo", "")
                url = recurso.get("url", "")

                if tipo == "imagen":
                    st.markdown(f"**Imagen {i}**")

                    st.image(
                        url,
                        caption=armar_caption_multimedia(recurso),
                        use_container_width=True
                    )

                elif tipo == "sonido":
                    st.markdown(f"**Sonido {i}**")

                    st.audio(url)

                    caption = armar_caption_multimedia(recurso)

                    if caption:
                        st.caption(caption)

                else:
                    st.markdown(f"**Recurso multimedia {i}**")
                    st.write(url)