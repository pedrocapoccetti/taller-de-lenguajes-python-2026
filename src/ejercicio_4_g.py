from ejercicio_4_f import insertar_registro_y_actualizar_processed


def agregar_nuevos_registros(raw_path,
    delimiter,
    id_col="occurrenceID",
    encoding="utf-8",
    cantidad=1
    ):
    """
    Ejercicio 4.g:
    Inserta varios registros en una sola ejecución reutilizando 4.f.

    cantidad: número de registros a insertar
    """

    processed_path = None

    for i in range(cantidad):
        print(f"\n--- Ingreso del registro {i + 1} ---")
        processed_path = insertar_registro_y_actualizar_processed(
            raw_path=raw_path,
            delimiter=delimiter,
            id_col=id_col,
            encoding=encoding
        )

    return processed_path