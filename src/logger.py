import os
from datetime import datetime

LOG_PATH = os.path.join(os.path.dirname(__file__), "..", "logs", "operations.log")

def obtener_fecha_hora():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def registrar_operacion(dataset, operacion, cantidad_registros, estado=None):
    os.makedirs(os.path.dirname(LOG_PATH), exist_ok=True)

    # verificar si el archivo existe y tiene contenido
    existe = os.path.exists(LOG_PATH)
    esta_vacio = not existe or os.path.getsize(LOG_PATH) == 0

    with open(LOG_PATH, "a", encoding="utf-8") as f:
        
        # escribir header solo si no existe o está vacío
        if esta_vacio:
            header = "fecha | dataset | operacion | cantidad_registros | estado"
            f.write(header + "\n")

        linea = f"{obtener_fecha_hora()} | {dataset} | {operacion} | {cantidad_registros} registros"
        
        if estado:
            linea += f" | {estado}"
        else:
            linea += " |"

        f.write(linea + "\n")

def leer_log():
    if not os.path.exists(LOG_PATH) or os.path.getsize(LOG_PATH) == 0:
        return []
    
    registros = []
    with open(LOG_PATH, encoding="utf-8") as f:
        for linea in f:
            partes = [p.strip().strip("'") for p in linea.strip().split("|")]
            
            # Ignorar encabezado
            if partes and partes[0].lower() == 'fecha': 
                continue
            
            # Validar que haya 5 columnas
            if len(partes) == 5:
                registro = {
                    "fecha": partes[0],
                    "dataset": partes[1],
                    "operacion": partes[2],
                    "cantidad_registros": partes[3],
                    "estado": partes[4]
                }
                registros.append(registro)
    return registros