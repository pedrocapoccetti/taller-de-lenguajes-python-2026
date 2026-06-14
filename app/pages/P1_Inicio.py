import streamlit as st
import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), "..", "..", "src"))

from app_sidebar import render_sidebar

render_sidebar()

st.title("🌿 BiodiversiData")

st.markdown("""
## Bienvenido

**BiodiversiData** es una aplicación para explorar y analizar datos de biodiversidad
provenientes de tres datasets científicos: IADIZA, iNaturalist y Xeno-canto.

### Propósito
Permitir la consulta, búsqueda y visualización de registros de ocurrencias de especies,
facilitando el análisis de datos de biodiversidad en Argentina. Esto incluye la
posibilidad de ver fotos y reproducir grabaciones de los avistamientos de las distintos
especímenes.

### Importancia del análisis de datos de biodiversidad
El estudio de la biodiversidad es fundamental para comprender los ecosistemas,
monitorear especies en peligro y tomar decisiones de conservación informadas.

### ¿Qué es el estándar Darwin Core?
Darwin Core es un estándar internacional para compartir información sobre
biodiversidad. Define un conjunto de términos comunes para describir
ocurrencias de especies, como scientificName, occurrenceID, countryCode, etc.
- **Documentación oficial**: https://dwc.tdwg.org/
- **Guía de términos**: https://dwc.tdwg.org/terms/.

### Cómo navegar la aplicación
Usá el **menú lateral izquierdo** para moverte entre páginas.
- **📊 Estado del sistema**: información sobre las operaciones realizadas 
sobre los datasets cargados.
- **🔍 Búsqueda**: buscá registros por columnas, accedé al detalle de los registros
buscados y exportá tus resultados.
- **📈 Visualización**: gráficos y estadísticas que muestran las características
principales de cada dataset.
- **📝 Gestión de registros**: ingresá nuevos registros, cumpliendo con las reglas
de validación preestablecidas.
- **📁 Datasets**: accedé a la información principal de los datasets y a su 
documentación.
""")