import streamlit as st
import pandas as pd
import sys
import os

SRC = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "src"))
if SRC not in sys.path:
    sys.path.insert(0, SRC)


def obtener_errores_por_campo(registro, parametros):
    errores = {}

    lat_col = parametros.get("lat_col")
    lon_col = parametros.get("lon_col")

    lat = (registro.get(lat_col, "") or "").strip() if lat_col else ""
    lon = (registro.get(lon_col, "") or "").strip() if lon_col else ""
    cc = (registro.get("countryCode", "") or "").strip()
    fecha = (registro.get("eventDate", "") or "").strip()

    # scientificName
    if "scientificName" in registro and registro["scientificName"].strip() == "":
        errores["scientificName"] = "Este campo no debería quedar vacío."

    # Coordenadas: completitud
    if lat_col and lon_col:
        if lat != "" and lon == "":
            errores[lon_col] = "Si ingresas latitud, también debes ingresar longitud."
        if lon != "" and lat == "":
            errores[lat_col] = "Si ingresas longitud, también debes ingresar latitud."

    # Coordenadas: tipo y rango
    if lat != "":
        try:
            lat_v = float(lat)
            if not (-90 <= lat_v <= 90):
                errores[lat_col] = "La latitud debe estar entre -90 y 90."
        except:
            errores[lat_col] = "La latitud debe ser un número."

    if lon != "":
        try:
            lon_v = float(lon)
            if not (-180 <= lon_v <= 180):
                errores[lon_col] = "La longitud debe estar entre -180 y 180."
        except:
            errores[lon_col] = "La longitud debe ser un número."

    # CountryCode
    if cc != "":
        if len(cc) != 2 or not cc.isalpha():
            errores["countryCode"] = "countryCode debe tener exactamente 2 letras."

    # eventDate (validación simple)
    if fecha != "":
        if len(fecha) < 4:
            errores["eventDate"] = "eventDate no parece tener un formato válido."

    return errores


# ---------------------------------------------------------------------
# Helper: vista previa por condición (solo UI, no reemplaza la lógica
# real 6.C)
# ---------------------------------------------------------------------

def preview_por_condicion(df, columna, operador, valor):
    serie = df[columna].astype(str).str.strip()
    valor = str(valor).strip()

    # intentar comparación numérica si se puede
    try:
        serie_num = pd.to_numeric(serie, errors="coerce")
        valor_num = float(valor)

        if operador == "==":
            return df[serie_num == valor_num]
        elif operador == "!=":
            return df[serie_num != valor_num]
        elif operador == ">":
            return df[serie_num > valor_num]
        elif operador == ">=":
            return df[serie_num >= valor_num]
        elif operador == "<":
            return df[serie_num < valor_num]
        elif operador == "<=":
            return df[serie_num <= valor_num]
        else:
            return pd.DataFrame()
    except:
        # comparación textual
        if operador == "==":
            return df[serie == valor]
        elif operador == "!=":
            return df[serie != valor]
        else:
            # >, >=, <, <= no tienen sentido textual en esta preview
            return pd.DataFrame()