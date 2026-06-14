import pandas as pd
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
LOG_PATH = ROOT / "logs" / "operations.log"

OPERACIONES = ["INSERT", "UPDATE", "DELETE", "ERROR"]


def leer_logs(log_path=LOG_PATH):
    """
    Lee el archivo de logs de operaciones y lo convierte en un DataFrame.

    Formato esperado de cada línea:
    fecha | OPERACION | dataset=nombre | detalle...
    """

    columnas = ["fecha", "operacion", "dataset", "detalle"]

    if not log_path.exists():
        return pd.DataFrame(columns=columnas)

    filas = []

    with open(log_path, "r", encoding="utf-8") as archivo:
        for linea in archivo:
            partes = linea.strip().split(" | ")

            if len(partes) < 2:
                continue

            fecha = partes[0]
            operacion = partes[1]

            dataset = ""
            resto = []

            for parte in partes[2:]:
                if parte.startswith("dataset="):
                    dataset = parte.replace("dataset=", "")
                else:
                    resto.append(parte)

            filas.append({
                "fecha": fecha,
                "operacion": operacion,
                "dataset": dataset,
                "detalle": " | ".join(resto)
            })

    df_logs = pd.DataFrame(filas, columns=columnas)

    if not df_logs.empty:
        df_logs["fecha"] = pd.to_datetime(
            df_logs["fecha"],
            errors="coerce"
        )

    return df_logs


def filtrar_logs(df_logs, tipo="Todas", fechas=None):
    """
    Filtra el DataFrame de logs por tipo de operación y rango de fechas.
    """

    if df_logs.empty:
        return df_logs.copy()

    df_filtrado = df_logs.copy()

    if tipo != "Todas":
        df_filtrado = df_filtrado[
            df_filtrado["operacion"] == tipo
        ]

    if fechas is not None and len(fechas) == 2:
        inicio = pd.to_datetime(fechas[0])
        fin = pd.to_datetime(fechas[1]) + pd.Timedelta(days=1)

        df_filtrado = df_filtrado[
            (df_filtrado["fecha"] >= inicio)
            &
            (df_filtrado["fecha"] < fin)
        ]

    return df_filtrado


def calcular_metricas_operaciones(df_logs):
    """
    Calcula la cantidad de operaciones por tipo.
    """

    metricas = {}

    for operacion in OPERACIONES:
        if df_logs.empty:
            metricas[operacion] = 0
        else:
            metricas[operacion] = (
                df_logs["operacion"] == operacion
            ).sum()

    return metricas