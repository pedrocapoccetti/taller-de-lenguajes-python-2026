import streamlit as st
import os
import sys

SRC = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "src"))
if SRC not in sys.path:
    sys.path.insert(0, SRC)

PAGINAS = os.path.abspath(os.path.join(os.path.dirname(__file__), "pages"))

st.set_page_config(
    page_title="BiodiversiData",
    page_icon="🌿",
    layout="wide"
)

# Definimos las páginas manualmente para excluir "P7_Ficha_de_datos.py"
path_inicio = os.path.join(PAGINAS, "P1_Inicio.py")
pagina_inicio = st.Page(path_inicio, default=True)
                        
path_estado = os.path.join(PAGINAS, "P2_Estado_del_sistema.py")
pagina_estado = st.Page(path_estado)

path_busqueda = os.path.join(PAGINAS, "P3_Busqueda.py")
pagina_busqueda = st.Page(path_busqueda)
                          
path_visualizacion = os.path.join(PAGINAS, "P4_Visualizacion.py")
pagina_visualizacion = st.Page(path_visualizacion)

path_gestion = os.path.join(PAGINAS, "P5_Gestion_de_registros.py")
pagina_gestion = st.Page(path_gestion)

path_datasets = os.path.join(PAGINAS, "P6_Datasets.py")
pagina_datasets = st.Page(path_datasets)

path_ficha = os.path.join(PAGINAS, "P7_Ficha_de_datos.py")
pagina_ficha = st.Page(path_ficha)

# Registramos las páginas a mostrarse
pg = st.navigation(
    [
        pagina_inicio,
        pagina_estado,
        pagina_busqueda,
        pagina_visualizacion,
        pagina_gestion,
        pagina_datasets,
        pagina_ficha
    ],
    position="hidden"
)

# Menú definido manualmente
st.sidebar.title("🌿 BiodiversiData")
st.sidebar.markdown("Navegá entre las páginas del menú.")

st.sidebar.page_link(
    path_inicio, 
    label="Inicio", 
    icon="🌿"
)

st.sidebar.page_link(
    path_estado, 
    label="Estado del sistema", 
    icon="📊"
)

st.sidebar.page_link(
    path_busqueda, 
    label="Búsqueda", 
    icon="🔍"
)

st.sidebar.page_link(
    path_visualizacion, 
    label="Visualización", 
    icon="📈"
)

st.sidebar.page_link(
    path_gestion, 
    label="Gestión de registros", 
    icon="📝"
)

st.sidebar.page_link(
    path_datasets, 
    label="Datasets", 
    icon="📁"
)

pg.run()