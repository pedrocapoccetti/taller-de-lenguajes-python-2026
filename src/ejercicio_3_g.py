import csv
from filepaths import IADIZA_PATH, INATURALIST_PATH, XENOCANTO_PATH
from constants import CAMPOS_DE_FECHA_IADIZA, CAMPOS_DE_FECHA_INATURALIST, CAMPOS_DE_FECHA_XENOCANTO
from constants import CAMPOS_TAXONOMICOS_IADIZA, CAMPOS_TAXONOMICOS_INATURALIST, CAMPOS_TAXONOMICOS_XENOCANTO
from constants import COORDENADAS_SUDAMERICA
from ejercicio_2 import obtener_indices_columnas
from ejercicio_3_ab import buscar_columnas_longitud_latitud, detectar_valor_coordenada_incorrecto, detectar_coordenada_faltante, detectar_valor_faltante
from ejercicio_3_c import clasificar_fecha

########################################################################################################
### FUNCIONES DE USO GENERAL
########################################################################################################

def obtener_campos_de_fecha(path):
    """ 
    La función recibe un path y devuelve una lista con los nombres de sus campos de fecha, utilizando las constantes definidas en el módulo de constantes.
    """
    if path == IADIZA_PATH:
        return CAMPOS_DE_FECHA_IADIZA
    elif path == INATURALIST_PATH:
        return CAMPOS_DE_FECHA_INATURALIST
    elif path == XENOCANTO_PATH:
        return CAMPOS_DE_FECHA_XENOCANTO



def obtener_campos_taxonomicos(path):
    """ 
    La función recibe un path y devuelve una lista con los nombres de sus campos taxonómicos, utilizando las constantes definidas en el módulo de constantes.
    """
    if path == IADIZA_PATH:
        return CAMPOS_TAXONOMICOS_IADIZA
    elif path == INATURALIST_PATH:
        return CAMPOS_TAXONOMICOS_INATURALIST
    elif path == XENOCANTO_PATH:
        return CAMPOS_TAXONOMICOS_XENOCANTO



def obtener_indices_lista_de_campos(path, delimiter, lista_de_campos):
    """ 
    La función recibe un path, un delimiter y una lista de campos a ser buscados.
    Retorna una lista con los índices de las columnas a buscar.
    Esta función se utiliza para buscar los índices de los distintos grupos de campos a ser validados.
    """
    columnas = obtener_indices_columnas(path,delimiter)
    return [item for item, col in columnas if col in lista_de_campos]


########################################################################################################
### FUNCIONES PUNTO 3.G
########################################################################################################

def obtener_resumen_calidad(path, delimiter):
    """ 
    La función recibe un path y delimiter y devuelve un diccionario con el resultado del análisis de calidad de los datos del dataset objetivo. En el mismo se comprueban:
    -cantidad de registros,
    -cantidad de registros con coordenadas inválidas,
    -cantidad de registros con fechas inválidas,
    -cantidad de registros duplicados,
    -cantidad de registros con información taxonómica incompleta.
    """
    # Abrimos el archivo y leemos las columnas
    with open(path, encoding="utf-8") as f:
        reader = csv.reader(f, delimiter=delimiter)
        next(reader)

        # Definimos un diccionario que aloja las distintas variables que acumulan los resultados a informar
        resultado = {
            'total_registros' : 0,
            'total_coordenadas_invalidas' : 0,
            'total_fechas_invalidas' : 0,
            'total_duplicados' : 0,
            'total_info_taxonomica_incompleta' : 0
        }

        # Extraemos la posición de las columas de longitud y latitud
        lon_col, lat_col = buscar_columnas_longitud_latitud(path, delimiter)
        
        # Extraemos la posición de las columnas de fecha
        lista_de_campos_fecha = obtener_campos_de_fecha(path)
        lista_fecha_col = obtener_indices_lista_de_campos(path, delimiter,lista_de_campos_fecha)

        # Seteamos las variables para verificar duplicados
        ids_vistos = set()
        duplicados = set()

        # Extraemos la posición de las columnas taxonómicas
        lista_de_campos_taxo = obtener_campos_taxonomicos(path)
        lista_taxo_col = obtener_indices_lista_de_campos(path, delimiter,lista_de_campos_taxo)


        # Leemos el dataset fila por fila y analizamos los campos a informar
        for row in reader:
            
            # Acumulamos un registro
            resultado['total_registros'] += 1
            
            # Comprobamos si los valores de las coordenadas son incorrectos o inválidos y acumulamos
            ### Modificamos este fragmento luego de resolver los puntos 3.H y 3.I, incluyendo las coordenadas de Sudamérica
            if detectar_valor_coordenada_incorrecto(row[lon_col],COORDENADAS_SUDAMERICA['LON_MIN_SA'],COORDENADAS_SUDAMERICA['LON_MAX_SA']) or detectar_valor_coordenada_incorrecto(row[lat_col],COORDENADAS_SUDAMERICA['LAT_MIN_SA'],COORDENADAS_SUDAMERICA['LAT_MAX_SA']) or detectar_coordenada_faltante(row[lon_col],row[lat_col]):
                resultado['total_coordenadas_invalidas'] += 1
            
            # Comprobamos si los campos de fecha tienen al menos un valor inválido y acumulamos
            fecha_invalida = False
            for elemento in lista_fecha_col:
                fecha_clasificada = clasificar_fecha(row[elemento])
                if (fecha_clasificada == "Fecha con formato inválido") or (fecha_clasificada == "Fecha futura"):
                    fecha_invalida = True
                    break
            if fecha_invalida:
                resultado['total_fechas_invalidas'] += 1

            # Comprobamos si el id ya es único o duplicado
            id_actual = row[0]

            if id_actual in ids_vistos:
                duplicados.add(id_actual)
            else:
                ids_vistos.add(id_actual)
            
            # Comprobamos si los campos de información taxonómica tienen al menos un valor inválido y acumulamos
            info_taxonomica_incompleta = False
            for elemento in lista_taxo_col:
                if detectar_valor_faltante(row[elemento]):
                    info_taxonomica_incompleta = True
                    break
            if info_taxonomica_incompleta:
                resultado['total_info_taxonomica_incompleta'] += 1

        resultado['total_duplicados'] = len(duplicados)
            
        return resultado
            


def imprimir_resumen_calidad(resultado):
    """ 
    La función recibe un diccionario que representa los resultados del análisis de calidad del dataset y lo imprime.
    """
    print("="*50)
    print(f"Cantidad total de registros: {resultado['total_registros']}")
    print(f"Cantidad total de registros con coordenadas inválidas: {resultado['total_coordenadas_invalidas']}")
    print(f"Cantidad total de registros con fechas inválidas: {resultado['total_fechas_invalidas']}")
    print(f"Cantidad total de registros duplicados: {resultado['total_duplicados']}")
    print(f"Cantidad total de registros con información taxonómica incompleta: {resultado['total_info_taxonomica_incompleta']}")
    print("="*50)