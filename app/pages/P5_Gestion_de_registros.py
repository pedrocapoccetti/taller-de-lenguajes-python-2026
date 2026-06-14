import streamlit as st
import pandas as pd
import sys
import os
from datetime import datetime
from pathlib import Path

SRC = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "src"))
if SRC not in sys.path:
    sys.path.insert(0, SRC)

from filepaths import IADIZA_PATH, INATURALIST_PATH, XENOCANTO_PATH
from ejercicio_4_b import inicializar_registro
from ejercicio_4_c import(
    definir_parametros_validacion,
    validar_registro
)
from ejercicio_4_f import(
    insertar_registro_desde_formulario,
    construir_processed_path
)
from app_sidebar import(
    DATASETS,
    render_sidebar
)
from ejercicio_5_d import(
    validar_campo,
    actualizar_registro_multiple_validado
)
from ejercicio_6_a import eliminar_por_id
from ejercicio_6_b import eliminar_por_valores
from ejercicio_6_c import eliminar_por_condicion
from app_gestion_registros import(
    obtener_errores_por_campo,
    preview_por_condicion
)


render_sidebar()

st.title("📝 Gestión de registros")


# ---------------------------------------------------------------------
# 1) Dataset activo desde el sidebar
# ---------------------------------------------------------------------

dataset_nombre = st.session_state.get("dataset_nombre")

if not dataset_nombre:
    st.error("No hay dataset seleccionado en el sidebar.")
    st.stop()

st.info(f"Dataset activo: {dataset_nombre}")

# ---------------------------------------------------------------------
# NUEVA SECCIÓN: SELECTOR DE OPERACIÓN
# ---------------------------------------------------------------------

operacion = st.selectbox(
    "Seleccioná la operación que querés realizar",
    [
        "Insertar registro",
        "Editar registro",
        "Eliminar registro"
    ],
    key="p5_operacion"
)

# Limpiar estados viejos cuando cambia la operación
if st.session_state.get("p5_operacion_anterior") != operacion:
    st.session_state.pop("registro_encontrado", None)
    st.session_state.pop("delete_mode", None)
    st.session_state.pop("delete_columna", None)
    st.session_state.pop("delete_valores", None)
    st.session_state.pop("delete_operador", None)
    st.session_state.pop("delete_valor", None)
    st.session_state.pop("preview_delete_df", None)
    st.session_state["p5_operacion_anterior"] = operacion

# ---------------------------------------------------------------------
# 2) Obtener config del dataset
# ---------------------------------------------------------------------

config = DATASETS[dataset_nombre]
delimiter = config["sep"]
encoding = config["encoding"]

if dataset_nombre == "IADIZA":
    raw_path = IADIZA_PATH
elif dataset_nombre == "iNaturalist":
    raw_path = INATURALIST_PATH
elif dataset_nombre == "Xeno-canto":
    raw_path = XENOCANTO_PATH
else:
    st.error("Dataset no reconocido.")
    st.stop()

id_col = "occurrenceID"


# ---------------------------------------------------------------------
# 3) Registro base y parámetros de validación
# ---------------------------------------------------------------------

registro_base = inicializar_registro(raw_path, delimiter, id_col=id_col)
parametros = definir_parametros_validacion(raw_path, delimiter)


# Campos principales visibles en el formulario
campos = [
    "scientificName",
    "decimalLatitude",
    "decimalLongitude",
    "eventDate",
    "countryCode",
    "stateProvince",
    "locality"
]

campos_visibles = [c for c in campos if c in registro_base]


# ---------------------------------------------------------------------
# 5) Formulario
# ---------------------------------------------------------------------

if operacion == "Insertar registro":

    st.subheader("Inserción de un nuevo registro")
    
    with st.form("form_insertar"):

        st.write("Completá los datos del nuevo registro")

        valores = {}
        for campo in campos_visibles:
            valores[campo] = st.text_input(campo)

        submit = st.form_submit_button("Insertar registro")

        if submit:
            registro = registro_base.copy()
            registro.update(valores)

            valido = validar_registro(registro, parametros)
            errores_por_campo = obtener_errores_por_campo(registro, parametros)

            if not valido:
                st.error("❌ El registro no pasó las validaciones.")

                for campo, mensaje in errores_por_campo.items():
                    st.warning(f"**{campo}**: {mensaje}")

            else:
                try:
                    with st.spinner("Insertando registro... por favor espere"):
                        processed_path = insertar_registro_desde_formulario(
                            raw_path=raw_path,
                            registro=registro,
                            delimiter=delimiter,
                            id_col=id_col
                        )
                

                        df = pd.read_csv(
                            processed_path,
                            sep=delimiter,
                            encoding=encoding,
                            dtype=str,
                            low_memory=False
                        )

                        st.session_state["dataset_df"] = df

                    st.success("✅ Registro insertado correctamente")

                except Exception as e:
                    st.error(f"Error al insertar: {e}")

# ---------------------------------------------------------------------
# 4.b y c
# ---------------------------------------------------------------------

elif operacion == "Editar registro":

    st.subheader("Editar registro existente")

    df = st.session_state.get("dataset_df")

    if df is None:
        st.error("No hay dataset cargado.")
        st.stop()

    st.markdown("### Buscar registro por ID")

    id_busqueda = st.text_input("Ingrese el ID del registro")

    buscar = st.button("Buscar")

    if buscar:

        if not id_busqueda:
            st.warning("⚠️ Ingrese un ID")
        else:
            if id_col not in df.columns:
                st.error(f"La columna {id_col} no existe en el dataset")
            else:
                resultado = df[
                    df[id_col].astype(str).str.strip() == id_busqueda.strip()
                ]

                if resultado.empty:
                    st.error("❌ No se encontró ningún registro con ese ID")
                else:
                    st.success("✅ Registro encontrado")
                    st.dataframe(resultado, use_container_width=True)
                    st.session_state["registro_encontrado"] = resultado

    st.divider()

    st.markdown("### Editar campos del registro")

    registro_df = st.session_state.get("registro_encontrado")

    if registro_df is None or registro_df.empty:
        st.info("Primero buscá un registro por ID.")
    else:
        registro = registro_df.iloc[0].to_dict()

        st.write("Podés editar los campos del registro encontrado:")

        with st.form("form_editar_registro"):

            valores_editados = {}

            for campo, valor_actual in registro.items():
                valores_editados[campo] = st.text_input(
                    campo,
                    value="" if pd.isna(valor_actual) else str(valor_actual)
                )

            submit_editar = st.form_submit_button("Actualizar registro")

            if submit_editar:
                cambios = {}

                for campo, valor_original in registro.items():
                    nuevo_valor = valores_editados[campo]
                    original = "" if pd.isna(valor_original) else str(valor_original)

                    if nuevo_valor != original:
                        cambios[campo] = nuevo_valor

                if not cambios:
                    st.info("No se detectaron cambios.")
                else:
                    errores = []

                    for columna, nuevo_valor in cambios.items():
                        es_valido, mensaje = validar_campo(raw_path, columna, nuevo_valor)
                        if not es_valido:
                            errores.append((columna, mensaje))

                    if errores:
                        st.error("No se pudo actualizar el registro. Hay errores de validación.")
                        for columna, mensaje in errores:
                            st.warning(f"{columna}: {mensaje}")
                    else:
                        try:
                            processed_path = construir_processed_path(raw_path)

                            if not os.path.exists(processed_path):
                                processed_path = raw_path

                            actualizar_registro_multiple_validado(
                                path_entrada=processed_path,
                                delimiter=delimiter,
                                path_salida=processed_path,
                                occurrence_id=str(registro[id_col]).strip(),
                                cambios=cambios
                            )

                            df_actualizado = pd.read_csv(
                                processed_path,
                                sep=delimiter,
                                encoding=encoding,
                                dtype=str,
                                low_memory=False
                            )

                            st.session_state["dataset_df"] = df_actualizado

                            ROOT = Path(__file__).resolve().parent.parent.parent
                            LOG_PATH = ROOT / "logs" / "operations.log"
                            LOG_PATH.parent.mkdir(parents=True, exist_ok=True)

                            with open(LOG_PATH, "a", encoding="utf-8") as log_file:
                                log_file.write(
                                    f"{datetime.now()} | UPDATE | dataset={os.path.basename(processed_path)} | id={registro[id_col]}\n"
                                )

                            st.success("Registro actualizado correctamente ✅")
                            st.write("Resumen de cambios aplicados:")
                            for columna, nuevo_valor in cambios.items():
                                st.write(f"- {columna}: {nuevo_valor}")

                        except Exception as e:
                            st.error(f"Error al actualizar el registro: {e}")


# ---------------------------------------------------------------------
# NUEVA SECCIÓN: SELECTOR DE OPERACIÓN DE ELIMINACIÓN
# ---------------------------------------------------------------------

elif operacion == "Eliminar registro":

    st.subheader("Eliminar registro")

    df = st.session_state.get("dataset_df")

    if df is None:
        st.error("No hay dataset cargado.")
        st.stop()

    tipo_eliminacion = st.radio(
        "Seleccioná el tipo de eliminación",
        [
            "Por ID",
            "Por valor de columna",
            "Por condición"
        ],
        horizontal=True,
        key="p5_tipo_eliminacion"
    )

# ---------------------------------------------------------------------
# 4.d)
# ---------------------------------------------------------------------

    if tipo_eliminacion == "Por ID":

        st.markdown("### Eliminar por ID")

        with st.form("form_eliminar_id"):

            id_eliminar = st.text_input("Ingrese el ID del registro a eliminar")
            submit_eliminar = st.form_submit_button("Eliminar registro")

            if submit_eliminar:

                if not id_eliminar:
                    st.warning("Ingrese un ID.")
                else:
                    try:
                        processed_path = construir_processed_path(raw_path)

                        eliminar_por_id(
                            path_entrada=processed_path,
                            delimiter=delimiter,
                            path_salida=processed_path,
                            occurrence_id=id_eliminar.strip()
                        )

                        # recargar dataset en UI
                        import pandas as pd
                        df = pd.read_csv(
                            processed_path,
                            sep=delimiter,
                            encoding=encoding,
                            dtype=str,
                            low_memory=False
                        )

                        st.session_state["dataset_df"] = df

                        # logging
                        from datetime import datetime
                        from pathlib import Path

                        ROOT = Path(__file__).resolve().parent.parent.parent
                        LOG_PATH = ROOT / "logs" / "operations.log"
                        LOG_PATH.parent.mkdir(parents=True, exist_ok=True)

                        with open(LOG_PATH, "a", encoding="utf-8") as log_file:
                            log_file.write(
                                f"{datetime.now()} | DELETE | dataset={os.path.basename(processed_path)} | id={id_eliminar}\n"
                            )

                        st.success("Registro eliminado correctamente ✅")

                    except Exception as e:
                        st.error(f"Error al eliminar: {e}")


# =====================================================================
# 4.D - Eliminación por valor de columna
# =====================================================================

    elif tipo_eliminacion == "Por valor de columna":

        st.markdown("### Eliminar por valor de columna")

        with st.form("form_eliminar_por_valor"):
            columna_valor = st.selectbox(
                "Columna",
                options=list(df.columns),
                key="delete_columna_valor"
            )

            valores_raw = st.text_input(
                "Valor o valores a eliminar separados por coma",
                help="Ejemplo: AR, CL, UY"
            )

            submit_preview_valor = st.form_submit_button("Mostrar vista previa")

            if submit_preview_valor:
                valores = [v.strip() for v in valores_raw.split(",") if v.strip()]

                if not valores:
                    st.warning("Ingresá al menos un valor.")
                else:
                    preview_df = df[
                        df[columna_valor].astype(str).str.strip().isin(valores)
                    ]

                    st.session_state["delete_mode"] = "valor"
                    st.session_state["delete_columna"] = columna_valor
                    st.session_state["delete_valores"] = valores
                    st.session_state["preview_delete_df"] = preview_df

        if st.session_state.get("delete_mode") == "valor":
            preview_df = st.session_state.get("preview_delete_df", pd.DataFrame())

            if preview_df.empty:
                st.info("No hay registros para eliminar con esos valores.")
            else:
                st.write(f"Registros que serán eliminados: **{len(preview_df)}**")
                st.dataframe(preview_df, use_container_width=True)

                confirmar_valor = st.checkbox(
                    "Confirmo la eliminación por valor de columna",
                    key="confirmar_delete_valor"
                )

                if confirmar_valor and st.button("Eliminar registros por valor"):
                    try:
                        processed_path = construir_processed_path(raw_path)

                        eliminar_por_valores(
                            path_entrada=processed_path,
                            delimiter=delimiter,
                            path_salida=processed_path,
                            columna=st.session_state["delete_columna"],
                            valores=st.session_state["delete_valores"]
                        )

                        df_actualizado = pd.read_csv(
                            processed_path,
                            sep=delimiter,
                            encoding=encoding,
                            dtype=str,
                            low_memory=False
                        )

                        st.session_state["dataset_df"] = df_actualizado

                        ROOT = Path(__file__).resolve().parent.parent.parent
                        LOG_PATH = ROOT / "logs" / "operations.log"
                        LOG_PATH.parent.mkdir(parents=True, exist_ok=True)

                        with open(LOG_PATH, "a", encoding="utf-8") as log_file:
                            log_file.write(
                                f"{datetime.now()} | DELETE | dataset={os.path.basename(processed_path)} | "
                                f"modo=valor | columna={st.session_state['delete_columna']} | "
                                f"valores={st.session_state['delete_valores']}\n"
                            )

                        st.success("Registros eliminados correctamente ✅")

                        st.session_state.pop("delete_mode", None)
                        st.session_state.pop("delete_columna", None)
                        st.session_state.pop("delete_valores", None)
                        st.session_state.pop("preview_delete_df", None)

                    except Exception as e:
                        st.error(f"Error al eliminar por valor: {e}")


# =====================================================================
# 4.D - Eliminación por condición
# =====================================================================

    elif tipo_eliminacion == "Por condición":

        st.markdown("### Eliminar por condición")

        with st.form("form_eliminar_por_condicion"):
            columna_cond = st.selectbox(
                "Columna para condición",
                options=list(df.columns),
                key="delete_columna_cond"
            )

            operador = st.selectbox(
                "Operador",
                options=["==", "!=", ">", ">=", "<", "<="],
                key="delete_operador_cond"
            )

            valor_cond = st.text_input(
                "Valor de comparación",
                key="delete_valor_cond"
            )

            submit_preview_cond = st.form_submit_button("Mostrar vista previa de condición")

            if submit_preview_cond:
                if not valor_cond.strip():
                    st.warning("Ingresá un valor para la condición.")
                else:
                    preview_df = preview_por_condicion(
                        df,
                        columna_cond,
                        operador,
                        valor_cond
                    )

                    st.session_state["delete_mode"] = "condicion"
                    st.session_state["delete_columna"] = columna_cond
                    st.session_state["delete_operador"] = operador
                    st.session_state["delete_valor"] = valor_cond.strip()
                    st.session_state["preview_delete_df"] = preview_df

        if st.session_state.get("delete_mode") == "condicion":
            preview_df = st.session_state.get("preview_delete_df", pd.DataFrame())

            if preview_df.empty:
                st.info("No hay registros que cumplan esa condición.")
            else:
                st.write(f"Registros que serán eliminados: **{len(preview_df)}**")
                st.write(f"Mostrando solo los primeros 100 registros de {len(preview_df)}")
                st.dataframe(preview_df.head(100), use_container_width=True)

                confirmar_cond = st.checkbox(
                    "Confirmo la eliminación por condición",
                    key="confirmar_delete_cond"
                )

                if confirmar_cond and st.button("Eliminar registros por condición"):
                    try:
                        processed_path = construir_processed_path(raw_path)

                        eliminar_por_condicion(
                            path_entrada=processed_path,
                            delimiter=delimiter,
                            path_salida=processed_path,
                            columnas=[st.session_state["delete_columna"]],
                            condicion=st.session_state["delete_operador"],
                            valor=st.session_state["delete_valor"]
                        )

                        df_actualizado = pd.read_csv(
                            processed_path,
                            sep=delimiter,
                            encoding=encoding,
                            dtype=str,
                            low_memory=False
                        )

                        st.session_state["dataset_df"] = df_actualizado

                        ROOT = Path(__file__).resolve().parent.parent.parent
                        LOG_PATH = ROOT / "logs" / "operations.log"
                        LOG_PATH.parent.mkdir(parents=True, exist_ok=True)

                        with open(LOG_PATH, "a", encoding="utf-8") as log_file:
                            log_file.write(
                                f"{datetime.now()} | DELETE | dataset={os.path.basename(processed_path)} | "
                                f"modo=condicion | columna={st.session_state['delete_columna']} | "
                                f"operador={st.session_state['delete_operador']} | "
                                f"valor={st.session_state['delete_valor']}\n"
                            )

                        st.success("Registros eliminados correctamente por condición ✅")

                        st.session_state.pop("delete_mode", None)
                        st.session_state.pop("delete_columna", None)
                        st.session_state.pop("delete_operador", None)
                        st.session_state.pop("delete_valor", None)
                        st.session_state.pop("preview_delete_df", None)

                    except Exception as e:
                        st.error(f"Error al eliminar por condición: {e}")

# ---------------------------------------------------------------------