import pandas as pd


def convertir_fecha_limite(fecha, es_fin=False):
    """
    Convierte una fecha de filtro a Timestamp UTC.

    Si es fecha final, suma un día y luego se usa comparación '<',
    para incluir todo el día seleccionado.

    Agregado para manejar las fechas con TZ de iNaturalist.
    """

    if fecha is None:
        return None

    fecha = pd.Timestamp(fecha)

    if fecha.tzinfo is None:
        fecha = fecha.tz_localize("UTC")
    else:
        fecha = fecha.tz_convert("UTC")

    if es_fin:
        fecha = fecha + pd.Timedelta(days=1)

    return fecha

def aplicar_filtros(df: pd.DataFrame,
                    nombres_cientificos=None,
                    observador=None,
                    paises=None,
                    provincias=None,
                    fecha_inicio=None,
                    fecha_fin=None) -> pd.DataFrame:
    """
    Aplica filtros combinados sobre el DataFrame.

    
    Maneja correctamente eventDate con o sin zona horaria,
    convirtiendo las fechas a UTC antes de comparar.
    """

    filtrado = df.copy()

    # Nombre científico (selector múltiple)
    if nombres_cientificos:
        filtrado = filtrado[filtrado["scientificName"].isin(nombres_cientificos)]

    # Observador (texto libre, case-insensitive)
    if observador:
        filtrado = filtrado[filtrado["recordedBy"].astype(str).str.contains(observador, case=False, na=False)]

    # País (selector múltiple)
    if paises:
        filtrado = filtrado[filtrado["country"].isin(paises)]

    # Provincia (selector múltiple)
    if provincias:
        filtrado = filtrado[filtrado["stateProvince"].isin(provincias)]

    # Se modificó la siguiente sección para manejar los casos de
    # iNaturalist que incluyen TimeZone
    if (
        "eventDate" in filtrado.columns
        and (fecha_inicio is not None or fecha_fin is not None)
    ):
        fechas_parseadas = pd.to_datetime(
            filtrado["eventDate"],
            errors="coerce",
            utc=True,
            format="mixed"
        )

        fecha_inicio_utc = convertir_fecha_limite(
            fecha_inicio,
            es_fin=False
        )

        fecha_fin_utc = convertir_fecha_limite(
            fecha_fin,
            es_fin=True
        )

        mascara_fecha = fechas_parseadas.notna()

        if fecha_inicio_utc is not None:
            mascara_fecha = mascara_fecha & (
                fechas_parseadas >= fecha_inicio_utc
            )

        if fecha_fin_utc is not None:
            mascara_fecha = mascara_fecha & (
                fechas_parseadas < fecha_fin_utc
            )

        filtrado = filtrado[mascara_fecha]

    return filtrado
