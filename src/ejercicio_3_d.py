#Ejercicio 3D(Duplicados)
#-------------------------------------------------------------------------------------------------------------------
import csv

def detectar_duplicados(path, delimiter, indice_id):
    ids_vistos = set()
    duplicados = set()
    with open(path, encoding="utf-8") as archivo:
        lector = csv.reader(archivo, delimiter=delimiter)
        next(lector)

        for fila in lector:
            id_actual = fila[indice_id]

            if id_actual in ids_vistos:
                duplicados.add(id_actual)
            else:
                ids_vistos.add(id_actual)

    return len(duplicados), list(duplicados)

#Funcion Principal

#Aclaracion :Se verificó el encabezado de cada  dataset con:
# for i, col in enumerate(datos[0]):
#     print(i, col)


def ejecutar_3d(path_iadiza, path_inaturalist, path_xenocanto):

    # IADIZA
    
    cantidad, ids = detectar_duplicados(path_iadiza, "\t", 0)

    print("[ RESULTADO IADIZA ]")
    print("Cantidad de duplicados:", cantidad)
    print("IDs duplicados:", ids)

    print("\n-------------------------\n")

    # INATURALIST
    
    cantidad, ids = detectar_duplicados(path_inaturalist, ",", 0)

    print("[ RESULTADO INATURALIST ]")
    print("Cantidad de duplicados:", cantidad)
    print("IDs duplicados:", ids)

    print("\n-------------------------\n")

    # XENOCANTO
    
    cantidad, ids = detectar_duplicados(path_xenocanto, ",", 0)

    print("[ RESULTADO XENO-CANTO ]")
    print("Cantidad de duplicados:", cantidad)
    print("IDs duplicados:", ids)
