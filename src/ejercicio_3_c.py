import csv
from datetime import datetime, timezone

########################################################################################################
### CONSTANTES DE USO GENERAL
########################################################################################################

### A partir de la exploración de los campos de fecha de los distintos datasets, se detectaron los siguientes formatos posibles de fecha.
FORMATOS_FECHA = [
    "%Y-%m-%dT%H:%M:%SZ",
    "%Y-%m-%dT%H:%M:%S.%fZ",
    "%Y-%m-%dT%H:%M:%S%z",
    "%d/%m/%Y %H:%M",
    "%d/%m/%Y",
    "%Y-%m-%d"
]


########################################################################################################
### FUNCIONES DE USO GENERAL
########################################################################################################

def intentar_parsear_fecha(valor):
    """
    La función recibe un valor e intenta parsear el valor con los distintos formatos de fecha.
    """
    valor_normalizado = valor.strip()
    for formato in FORMATOS_FECHA:
        try:
            return datetime.strptime(valor_normalizado,formato)
        except ValueError:
            continue
    return None



########################################################################################################
### FUNCIONES PUNTO 3.B
########################################################################################################

def clasificar_fecha(valor):
    """
    La función recibe un valor e intenta identificar:
    1. Si es una fecha con formato inválido.
    2. Si es una fecha futura.
    3. Si es una fecha válida
    """
    if valor == '':
        return "Fecha faltante"

    ### Validamos si es una fecha no interpretable
    fecha = intentar_parsear_fecha(str(valor))

    if fecha is None or fecha.year < 1900:
        return "Fecha con formato inválido"
    
    ### Validamos si es una fecha futura
    try:
        if fecha > datetime.now():
            return "Fecha futura"
    ### Manejamos la excepción de que el campo fecha contenga información del huso horario.        
    except TypeError: 
        fecha = fecha.astimezone(timezone.utc)
        if fecha > datetime.now(timezone.utc):
            return "Fecha futura"
    return "Fecha válida"



def analizar_columna_fecha(path, delimiter, indices_columnas_de_fecha):
    """ 
    La función recibe un path, delimiter y una lista de tuplas (índice de columna, nombre de columna) y aplica la función clasificar_fecha y recopila los resultados del análisis en un diccionario que es retornado.
    """
    resultados = {
        col_name : {
        'Fecha con formato inválido' : 0,
        'Fecha futura' : 0,
        'Fecha válida' : 0,
        'Fecha faltante' : 0
        }
        for col_index, col_name in indices_columnas_de_fecha
    }

    with open(path,encoding="utf-8") as f:
        reader = csv.reader(f, delimiter=delimiter)
        next(reader)

        for row in reader:
            for col_index, col_name in indices_columnas_de_fecha:
                valor = row[col_index]
                
                categoria = clasificar_fecha(valor)

                resultados[col_name][categoria] += 1

    return resultados



def imprimir_informe_columna_fecha(path, delimiter, indices_columnas_de_fecha):
    """
    La función recibe un path, delimiter y una lista de tuplas (índice de columna, nombre de columna), aplica la función analizar_columna_fecha e imprime los resultados para cada una de las columnas pasadas como parámetro.
    """
    resultado = analizar_columna_fecha(path, delimiter, indices_columnas_de_fecha)
    for col_name in resultado:
        print("-"*20)
        print(f"Columna '{col_name}'")        
        print('Registros con fecha con formato inválido:',resultado[col_name]["Fecha con formato inválido"])
        print('Registros con fecha futura:',resultado[col_name]["Fecha futura"])
        print('Registros con fecha válida:',resultado[col_name]["Fecha válida"])
        print('Registros con fecha faltante:',resultado[col_name]["Fecha faltante"])