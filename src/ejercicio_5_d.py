from ejercicio_3_ab import buscar_columnas_longitud_latitud, detectar_valor_coordenada_incorrecto, detectar_valor_faltante
from ejercicio_3_c import clasificar_fecha
from ejercicio_3_e import detectar_valor_no_permitido_cc
from ejercicio_3_g import obtener_campos_de_fecha
from ejercicio_5_b import actualizar_registro
from ejercicio_5_c import actualizar_registro_multiple
from constants import COORDENADAS_SUDAMERICA

def validar_campo(path, columna, valor):
    """
    La función recibe el nombre de una columna a ser validada y su valor para el registro a validar.
    Retorna True si es válido.
    Si no es válido, retorna False e imprime un texto en pantalla explicando el por qué.
    """
    
    ### En caso de que la columna sea de latitud
    if columna in ['decimalLatitude', 'LatitudeDecimal']:
        if detectar_valor_faltante(valor):
            return False, f"'{columna}': valor vacío o no numérico."
        if detectar_valor_coordenada_incorrecto(valor, COORDENADAS_SUDAMERICA['LAT_MIN_SA'], COORDENADAS_SUDAMERICA['LAT_MAX_SA']):
            return False, f"'{columna}': fuera del rango Sudamérica [{COORDENADAS_SUDAMERICA['LAT_MIN_SA']}, {COORDENADAS_SUDAMERICA['LAT_MAX_SA']}]."
        return True, f"'{columna}': válido."

    if columna in ['decimalLongitude', 'LongitudeDecimal']:
        if detectar_valor_faltante(valor):
            return False, f"'{columna}': valor vacío o no numérico."
        if detectar_valor_coordenada_incorrecto(valor, COORDENADAS_SUDAMERICA['LON_MIN_SA'], COORDENADAS_SUDAMERICA['LON_MAX_SA']):
            return False, f"'{columna}': fuera del rango Sudamérica [{COORDENADAS_SUDAMERICA['LON_MIN_SA']}, {COORDENADAS_SUDAMERICA['LON_MAX_SA']}]."
        return True, f"'{columna}': válido."

    ### En caso de que la columna sea de fecha
    campos_fecha = obtener_campos_de_fecha(path) or []

    if columna in campos_fecha:
        categoria = clasificar_fecha(valor)
        if categoria == "Fecha válida":
            return True, f"'{columna}': válido."
        return False, f"'{columna}': {categoria}."

    ### En caso de que la columna sea "countryCode"
    if columna == "countryCode":
        if detectar_valor_no_permitido_cc(valor):
            return False, f"'{columna}': valor '{valor}' no permitido."
        return True, f"'{columna}': válido."

    ### En caso de que la columna sea "coordinateUncertaintyInMeters"
    if columna == "coordinateUncertaintyInMeters":
        if detectar_valor_faltante(valor):
            return False, f"'{columna}': valor vacío o no numérico."
        try:
            numero = float(valor)
            if numero < 0:
                return False, f"'{columna}': valor negativo."
            if numero > 100:
                return False, f"'{columna}': valor excesivamente grande."
        except ValueError:
            return False, f"'{columna}': no es numérico."
        return True, f"'{columna}': válido."

    return True, f"'{columna}': sin validación específica, aceptado."



def actualizar_registro_validado(path_entrada, delimiter, path_salida, occurrence_id, columna, nuevo_valor):
    """
    La función recibe los siguientes parámetros:
    - path_entrada: ubicación del dataset de origen donde se buscarán el id y la columna ingresadas.
    - delimiter: delimiter del archivo del dataset.
    - path_salida: ubicación del dataset donde se guardará el valor modificado para el id y las columnas ingresadas.
    - occurrence_id: id del registro buscado.
    - columna: nombre de la columna con el valor a modificar.
    - nuevo_valor: nuevo valor para el id-columna ingresado.
    La función utiliza la función de validación 'validar_campo' para validar el contenido ingresado.
    La función genera una copia del dataset en el path de destino con los valores actualizados para la columna-id ingresado.
    """
    es_valido, mensaje = validar_campo(path_entrada, columna, nuevo_valor)
    if not es_valido:
        print("Error de validación:", mensaje)
        return
    actualizar_registro(path_entrada, delimiter, path_salida, occurrence_id, columna, nuevo_valor)



def actualizar_registro_multiple_validado(path_entrada, delimiter, path_salida, occurrence_id, cambios):
    """
    La función recibe los siguientes parámetros:
    - path_entrada: ubicación del dataset de origen donde se buscarán el id y la columna ingresadas.
    - delimiter: delimiter del archivo del dataset.
    - path_salida: ubicación del dataset donde se guardará el valor modificado para el id y las columnas ingresadas.
    - occurrence_id: id del registro buscado.
    - columna: nombre de la columna con el valor a modificar.
    - cambios: dict de {columna_a_modificar : nuevo_valor}.
    La función utiliza la función de validación 'validar_campo' para validar el contenido ingresado.
    La función genera una copia del dataset en el path de destino con los valores actualizados para las columnas incluidas en el diccionario.
    """
    errores = []
    for columna, nuevo_valor in cambios.items():
        es_valido, mensaje = validar_campo(path_entrada, columna, nuevo_valor)
        if not es_valido:
            errores.append(mensaje)

    if errores:
        print("Error de validación: no se aplicó ningún cambio.")
        for error in errores:
            print(" ->", error)
        return

    actualizar_registro_multiple(path_entrada, delimiter, path_salida, occurrence_id, cambios)

