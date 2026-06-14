from constants import ISO_3166_ALPHA2, CODIGOS_ESPECIALES

########################################################################################################
### FUNCIONES DE USO GENERAL
########################################################################################################

def detectar_valores_unicos(lista_de_valores):
    """ 
    La función recibe un path, delimiter y el índice de la columna CountryCode y devuelve los valores únicos presentes.
    Utilizamos esta función para detectar la lista de valores únicos del campo CountryCode.
    """
    resultado = []
    
    for item in lista_de_valores:
            resultado.append(item)
    
    return set(resultado)



########################################################################################################
### FUNCIONES PUNTO 3.E
########################################################################################################

def detectar_valor_no_permitido_cc(valor):
    """
    La función recibe un valor de CountryCode y devuelve True si es un valor no permitido.
    """
    valor = valor.strip().upper()

    # vacío o nulo
    if valor == "":
        return True

    # códigos especiales válidos
    if valor in CODIGOS_ESPECIALES:
        return False

    # debe tener exactamente 2 caracteres
    if len(valor) != 2:
        return True

    # debe existir en ISO 3166-1 alpha-2
    if valor not in ISO_3166_ALPHA2:
        return True

    return False


def detectar_valores_no_permitidos_cc(lista_de_valores):
    """ 
    La función recibe una lista de valores de CountryCode y devuelve la cuenta de valores no permitidos para su visualización.
    """
    resultado = 0

    for item in lista_de_valores:
        if detectar_valor_no_permitido_cc(item):
            resultado += 1
    
    return resultado