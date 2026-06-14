from ejercicio_2 import obtener_columnas
from ejercicio_3_ab import detectar_valor_coordenada_incorrecto, detectar_coordenada_faltante
from ejercicio_3_e import detectar_valor_no_permitido_cc


def definir_parametros_validacion(path, delimiter):
    columnas = obtener_columnas(path, delimiter)

    lat_col = None
    for cand in ("decimalLatitude", "latitudeDecimal"):
        if cand in columnas:
            lat_col = cand
            break

    lon_col = None
    for cand in ("decimalLongitude", "longitudeDecimal"):
        if cand in columnas:
            lon_col = cand
            break

    return {
        "lat_col": lat_col,
        "lon_col": lon_col
    }


def validar_registro(registro, parametros):
    lat_col = parametros.get("lat_col")
    lon_col = parametros.get("lon_col")

    lat = (registro.get(lat_col, "") or "").strip()
    lon = (registro.get(lon_col, "") or "").strip()
    cc = (registro.get("countryCode", "") or "").strip()
    
    # Corrección: reutilizo validaciones de ejercicio 3a y 3b.
    if detectar_coordenada_faltante(lon, lat):
        return False

    if lat != "" and detectar_valor_coordenada_incorrecto(lat, -90, 90):
        return False

    if lon != "" and detectar_valor_coordenada_incorrecto(lon, -180, 180):
        return False
    
    # Corrección: reutilizo validación de ejercicio 3e.
    if cc != "" and detectar_valor_no_permitido_cc(cc):
        return False

    return True