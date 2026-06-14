import pandas as pd
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
PROCESSED_DATASETS_DIR = ROOT / "processed_datasets"
MULTIMEDIA_DATASETS_DIR = ROOT / "raw_datasets"


# A partir de un análisis manual de la tabla, definimos para cada
# dataset con archivos multimedia (iNaturalist y Xeno-canto), un dict
# con las columnas de id, url, formato, tipo de multimedia, y otros
# campos que se mostrarán en streamlit

MULTIMEDIA_DATASETS = {
    "iNaturalist": {
        "subcarpeta": "Inaturalist",
        "archivo": "media.csv",
        "sep": ",",
        "encoding": "utf-8",
        "id_core": "id",
        "id_media": "id",
        "url_col": "identifier",
        "type_col": "type",
        "format_col": "format",
        "references_col": "references",
        "creator_col": "creator",
        "license_col": "license"
    },
    "Xeno-canto": {
        "subcarpeta": "xenocanto",
        "archivo": "Multimedia.txt",
        "sep": ",",
        "encoding": "utf-8",
        "id_core": "id",
        "id_media": "CoreId",
        "url_col": "Identifier",
        "type_col": "type",
        "format_col": "format",
        "caption_col": "caption",
        "creator_col": "creator",
        "license_col": "license"
    }
}


def cargar_multimedia_dataset(nombre_dataset):
    """
    Carga el archivo multimedia asociado al dataset.

    Si el dataset no tiene multimedia configurada o el archivo no existe,
    devuelve un DataFrame vacío.
    """

    if nombre_dataset not in MULTIMEDIA_DATASETS:
        return pd.DataFrame()

    config = MULTIMEDIA_DATASETS[nombre_dataset]
    ruta = MULTIMEDIA_DATASETS_DIR / config["subcarpeta"] / config["archivo"]

    if not ruta.exists():
        return pd.DataFrame()

    return pd.read_csv(
        ruta,
        sep=config["sep"],
        encoding=config["encoding"],
        dtype=str,
        low_memory=False
    )


def obtener_valor_limpio(fila, columna, valor_default=""):
    """
    La función recibe una fila, una columna y un valor por default.

    Si la columna no existe, el valor es nulo o está vacío, devuelve
    valor_default.
    """

    if columna not in fila.index:
        return valor_default

    valor = fila[columna]

    if pd.isna(valor):
        return valor_default

    valor = str(valor).strip()

    if valor == "" or valor.lower() == "nan":
        return valor_default

    return valor


def obtener_url_multimedia(fila, config):
    """
    La función recibe una fila y la columna configurada en 
    MULTIMEDIA_DATASETS y retorna la URL del recurso multimedia.
    """

    url_col = config.get("url_col")

    if url_col:
        url = obtener_valor_limpio(fila, url_col)

        if url != "":
            return url

    return ""


def es_imagen_inaturalist(fila):
    """
    La función recibe una fila multimedia de iNaturalist y determina si
    corresponde a una imagen.
    """

    tipo = obtener_valor_limpio(fila, "type").lower()
    formato = obtener_valor_limpio(fila, "format").lower()
    url = obtener_valor_limpio(fila, "identifier").lower()

    if tipo == "stillimage":
        return True

    if formato.startswith("image/"):
        return True

    extensiones_imagen = [
        ".jpg",
        ".jpeg",
        ".png"
    ]

    return any(extension in url for extension in extensiones_imagen)


def es_sonido_xenocanto(fila):
    """
    La función recibe una fila multimedia de Xeno-canto y determina si 
    corresponde a un sonido.

    Excluye:
    - imágenes
    - espectrogramas
    - oscilogramas
    - archivos png/jpg/jpeg
    """

    tipo = obtener_valor_limpio(fila, "type").lower()
    formato = obtener_valor_limpio(fila, "format").lower()
    caption = obtener_valor_limpio(fila, "caption").lower()
    identifier = obtener_valor_limpio(fila, "Identifier").lower()
    access_uri = obtener_valor_limpio(fila, "accessURI").lower()

    texto = f"{tipo} {formato} {caption} {identifier} {access_uri}"

    terminos_excluidos = [
        "StillImage",
        "image/",
        "Spectrogram",
        "Oscillogram"
    ]

    if any(termino in texto for termino in terminos_excluidos):
        return False

    if tipo == "sound":
        return True

    if formato.startswith("audio/"):
        return True

    extensiones_audio = [
        ".mp3",
        ".wav",
    ]

    return any(extension in texto for extension in extensiones_audio)


def obtener_multimedia(nombre_dataset, id_core):
    """
    La función recibe un nombre de dataset y un id_core.
    Devuelve los recursos multimedia asociados a una ocurrencia.

    Retorna una lista de diccionarios:
    [
        {
            "tipo": "imagen" o "sonido",
            "url": "...",
            "creator": "...",
            "license": "...",
            "references": "...",
            "caption": "..."
        }
    ]
    """

    if nombre_dataset not in MULTIMEDIA_DATASETS:
        return []

    config = MULTIMEDIA_DATASETS[nombre_dataset]

    df_media = cargar_multimedia_dataset(nombre_dataset)

    if df_media.empty:
        return []

    id_media = config["id_media"]

    if id_media not in df_media.columns:
        return []

    df_media[id_media] = df_media[id_media].astype(str)

    registros = df_media[
        df_media[id_media] == str(id_core)
    ]

    recursos = []

    for indice, fila in registros.iterrows():
        url = obtener_url_multimedia(fila, config)

        if url == "":
            continue

        if nombre_dataset == "iNaturalist":
            if not es_imagen_inaturalist(fila):
                continue

            recursos.append({
                "tipo": "imagen",
                "url": url,
                "creator": obtener_valor_limpio(fila, config.get("creator_col", "")),
                "license": obtener_valor_limpio(fila, config.get("license_col", "")),
                "references": obtener_valor_limpio(fila, config.get("references_col", ""))
            })

        elif nombre_dataset == "Xeno-canto":
            if not es_sonido_xenocanto(fila):
                continue

            recursos.append({
                "tipo": "sonido",
                "url": url,
                "creator": obtener_valor_limpio(fila, config.get("creator_col", "")),
                "license": obtener_valor_limpio(fila, config.get("license_col", "")),
                "caption": obtener_valor_limpio(fila, config.get("caption_col", "")),
                "format": obtener_valor_limpio(fila, config.get("format_col", ""))
            })

    return recursos


def armar_caption_multimedia(recurso):
    """
    La función recibe un recurso y construye un texto breve para 
    acompañar la imagen o sonido.
    """

    partes = []

    creator = recurso.get("creator", "")
    licencia = recurso.get("license", "")
    formato = recurso.get("format", "")
    caption = recurso.get("caption", "")

    if creator:
        partes.append(f"Creador: {creator}")

    if formato:
        partes.append(f"Formato: {formato}")

    if licencia:
        partes.append(f"Licencia: {licencia}")

    if caption:
        partes.append(caption)

    return " | ".join(partes)