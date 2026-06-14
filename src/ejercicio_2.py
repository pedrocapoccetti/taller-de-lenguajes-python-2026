import csv
from collections import Counter

########################################################################################################
### FUNCIONES PUNTO 2.A
########################################################################################################

def mostrar_primeras_filas(path, delimiter="\t", n=10):
    with open(path, encoding="utf-8") as f:
        reader = csv.reader(f, delimiter=delimiter)
        for i, row in enumerate(reader):
            if i < n:
                print(f"Fila {i+1}: {row}")
            else:
                break



########################################################################################################
### FUNCIONES PUNTO 2.B
########################################################################################################

def obtener_columnas(path, delimiter="\t"):   #
    with open(path, encoding="utf-8") as f:
        reader = csv.reader(f, delimiter=delimiter)
        encabezado = next(reader)
    return encabezado



########################################################################################################
### FUNCIONES PUNTO 2.C
########################################################################################################

def obtener_indices_columnas(path, delimiter="\t"):     # inciso c retorna posicion del indice de cada columna 
    columnas = obtener_columnas(path, delimiter)
    lista_indices = [(i, columna) for i, columna in enumerate(columnas)]
    return lista_indices



########################################################################################################
### FUNCIONES PUNTO 2.D
########################################################################################################

def contar_filas(path, delimiter="\t"):
    with open(path, encoding="utf-8") as f:
        reader = csv.reader(f, delimiter=delimiter)
        total = sum(1 for _ in reader)
    print(f"Total de registros: {total - 1}")  # -1 para no contar el encabezado
    return (total-1)



def contar_columnas(path, delimiter="\t"):
    with open(path, encoding="utf-8") as f:
        reader = csv.reader(f, delimiter=delimiter)
        encabezado = next(reader)
    total = len(encabezado)
    print(f"Total de columnas: {total}")
    return total



########################################################################################################
### FUNCIONES PUNTO 2.E
########################################################################################################

def columnas_con_nulos(path, delimiter=","): #inciso e retorna lista de columnas con al menos un nulo 
    with open(path, encoding="utf-8") as f:
        reader = csv.reader(f, delimiter=delimiter)
        columnas = next(reader)
        columnas_con_null = set()
        for row in reader:
            for i, valor in enumerate(row):
                if valor.strip() in {"", "NA", "null", "None"}:
                    columnas_con_null.add(columnas[i])

    return list(columnas_con_null)



########################################################################################################
### FUNCIONES PUNTO 2.H
########################################################################################################

def top_frecuencias(path, delimiter="\t"):
    nombre_columna = input("Ingresa el nombre de la columna: ").strip().lower()

    with open(path, encoding="utf-8") as f:
        reader = csv.reader(f, delimiter=delimiter)
        encabezado = next(reader)
        encabezado_normalizado = [col.strip().lower() for col in encabezado]

        if nombre_columna not in encabezado_normalizado:
            print(f"La columna '{nombre_columna}' no se encuentra en el dataset")
            return None

        indice = encabezado_normalizado.index(nombre_columna)
        valores = [row[indice] for row in reader if row[indice].strip() != ""]

    conteo = Counter(valores)
    top = conteo.most_common()
    
    # muestra segun la frencuencia que haya 
    if len(top) == 0:
        print("No hay valores en esta columna.")
        return None
    else:
        
        resultado = {k: v for k, v in top}
        return resultado
    


########################################################################################################
### FUNCIONES PUNTO 2.I
########################################################################################################

def estadisticas_columna(path, nombre_columna, tipo, delimiter="\t"):
    with open(path, encoding="utf-8") as f:
        reader = csv.reader(f, delimiter=delimiter)
        columnas = next(reader)
        
        if nombre_columna not in columnas:
            print(f"Columna '{nombre_columna}' no encontrada.")
            return None
        
        idx = columnas.index(nombre_columna)
        valores = []
        for row in reader:
            if idx < len(row) and row[idx].strip() not in ["", "NA", "null", "None"]:
                valores.append(row[idx].strip())

    if not valores:
        print("No hay valores válidos en la columna.")
        return None

    if tipo == "numeric":
        nums = [float(v) for v in valores]
        resultado = {
            "min": min(nums),
            "max": max(nums),
            "promedio": sum(nums) / len(nums)
        }

    elif tipo == "coordinate":
        nums = [float(v) for v in valores]
        resultado = {
            "min": min(nums),
            "max": max(nums)
        }

    elif tipo == "text":
        resultado = {
            "largo_min": min(len(v) for v in valores),
            "largo_max": max(len(v) for v in valores)
        }

    else:
        print(f"Tipo '{tipo}' no reconocido. Usar: numeric, coordinate, text.")
        return None

    return resultado



########################################################################################################
### FUNCIONES PUNTO 2.J
########################################################################################################

def detectar_columnas_vacias(path, delimiter):
    """
    La función recibe un path y un delimiter asociados a un dataset.
    Devuelve en una lista los nombres de aquellas columnas que no poseen ningún valor.
    """    
    with open(path, encoding="utf-8") as f:
        reader = csv.DictReader(f, delimiter=delimiter)
        ### Extraemos los nombres de las columnas del dataset
        columnas = reader.fieldnames

        ### Creamos un diccionario donde cada llave corresponde a una columna del dataset.
        ### Los valores son una variable booleana que se inicializa como True, representando el hecho de que comenzamos asumiendo que están vacíos.
        ### A medida que leemos las filas, cada booleano cambiará a False, según corresponda.
        columnas_vacias = {columna: True for columna in columnas}

        for row in reader:
            for columna in row:
                valor = row[columna]
                if valor.strip() not in ["", "NA", "null", "None"]:
                    columnas_vacias[columna] = False

    ### Creamos una variable resultado para almacenar las columnas que finalizan la lectura del dataset con los booleanos en True.
    resultado = [key for key,value in columnas_vacias.items() if value == True]

    return resultado