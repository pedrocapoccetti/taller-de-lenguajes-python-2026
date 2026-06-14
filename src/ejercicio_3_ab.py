import csv
from ejercicio_2 import obtener_indices_columnas

########################################################################################################
### FUNCIONES DE USO GENERAL
########################################################################################################

def retornar_valores_de_columna(path, delimiter, col_index):
    """ 
    La función recibe un path, delimiter y un índice de columnas y devuelve el conjunto de valores de esa columna como una lista.
    Esta función se utilizará para aislar los valores de las distintas columnas a ser validadas en los puntos 3.A-3.F, para el análisis individual de las distintas funciones creadas. Para el punto 3.G, recorreremos el dataset de manera completa y por única vez, obviando el uso de esta función.
    """
    values = []

    with open(path, encoding="utf-8") as f:
        reader = csv.reader(f, delimiter=delimiter)
        next(reader)
   
        for row in reader:
            values.append(row[col_index])
    
    return values



def buscar_columnas_longitud_latitud(path, delimiter):
    """
    La función recibe un path y delimiter como parámetros y utiliza la función que obtiene los índices de las columnas para obtener las posiciones de las columnas de longitud y latitud.
    """
    ### Ejecuto la función de buscar indices de columnas
    lista_tuplas_columna_indice = obtener_indices_columnas(path,delimiter)

    ### Creo variables para guardar los valores de los índices de longitud y latitud
    lon_col_index = -1
    lat_col_index = -1

    ### Recorro la tupla para buscar los valores de los índices
    for item in lista_tuplas_columna_indice:
        if item[1] == "longitudeDecimal" or item[1] == 'decimalLongitude':
            lon_col_index = lista_tuplas_columna_indice.index(item)
        if item[1] == "latitudeDecimal" or item[1] == 'decimalLatitude':
            lat_col_index = lista_tuplas_columna_indice.index(item)

    return lon_col_index, lat_col_index



def detectar_valor_coordenada_incorrecto(valor,limite_inferior,limite_superior):
    """ 
    La función recibe un valor de coordenada y un límite superior e inferior.
    Devuelve True si es un valor incorrecto y devuelve False si no lo es.
    """
    try:
        valor_numerico = float(valor.strip())
        if (valor_numerico < limite_inferior or valor_numerico > limite_superior):
            return True
        else:
            return False
    except ValueError:
        return True



def detectar_valor_faltante(valor):
    """ 
    La función recibe un valor y devuelve False si está vacío o no puede ser convertido a float.
    """
    if valor == '':
        return True
    try:
        float(valor)
        return False
    except ValueError:
        return True



########################################################################################################
### FUNCIONES PUNTO 3.A
########################################################################################################

def detectar_coordenadas_incorrectas(lista_de_valores,limite_inferior,limite_superior):
    """
    La función recibe una lista de valores de coordenadas de longitud o latitud, así cómo el límite inferior y superior admintidos.
    Devuelve la cantidad de registros de incorrectos para esa coordenada, y el listado de valores erróneos.
    """
    ### Defino variables para guardar valores incorrectos, así como listas para almacenarlos.
    incorrect_value_count = 0
    incorrect_value_list = []

    for item in lista_de_valores:
        if detectar_valor_coordenada_incorrecto(item,limite_inferior,limite_superior):
            incorrect_value_count += 1
            incorrect_value_list.append(item)
            
    return (incorrect_value_count, incorrect_value_list)



def imprimir_coordenadas_incorrectas(path, delimiter,limite_inferior_lon,limite_superior_lon,limite_inferior_lat,limite_superior_lat):
    """ 
    La función recibe un path y un delimiter y límites inferior y superior para longitud y latitud. Utiliza la función de detectar coordenadas incorrectas para imprimir los resultados del análisis: la cantidad de valores incorrectos y el listado de valores incorrectos para cada tipo de coordenada.
    """
    # Buscamos las posiciones de las columnas de longitud y latitud en el dataset
    lon_col, lat_col = buscar_columnas_longitud_latitud(path, delimiter)

    # Extraemos los valores para su análisis
    lon = retornar_valores_de_columna(path, delimiter,lon_col)
    lat = retornar_valores_de_columna(path, delimiter,lat_col)

    # Utilizamos la función para su validación
    resultados_lon = detectar_coordenadas_incorrectas(lon,limite_inferior_lon,limite_superior_lon)
    resultados_lat = detectar_coordenadas_incorrectas(lat,limite_inferior_lat,limite_superior_lat)

    # Análisis de coordenadas de longitud
    print(f'Registros con longitud incorrecta: {resultados_lon[0]}')
    print('-'*10)
    print('Lista de registros de longitud incorrectos')
    print(resultados_lon[1])

    # Análisis de coordenadas de latitud
    print()
    print(f'Registros con latitud incorrecta: {resultados_lat[0]}')
    print('-'*10)
    print('Lista de registros de latitud incorrectos')
    print(resultados_lat[1])
    
    return None



########################################################################################################
### FUNCIONES PUNTO 3.B
########################################################################################################

def detectar_coordenada_faltante(valor_longitud, valor_latitud):
    """
    La función recibe un par de coordenadas de longitud y latitud y devuelve True si uno esta presente y el otro faltante. 
    """
    if detectar_valor_faltante(valor_longitud) != detectar_valor_faltante(valor_latitud):
        return True
    else:
        return False



def contar_coordenadas_incompletas(lista_de_valores_lon, lista_de_valores_lat):
    """
    La función recibe dos listas de valores de longitud y latitud y devuelve la cantidad de pares de coordenadas incompletas.
    """    
    ### Defino una variable para guardar la cantidad de pares incompletos
    result = 0

    for i in range(len(lista_de_valores_lon)):
        if detectar_coordenada_faltante(lista_de_valores_lon[i], lista_de_valores_lat[i]):
            result += 1

    return result