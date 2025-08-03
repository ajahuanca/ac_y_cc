from app.evaluar_ejecucion_proyecto import evaluar_ejecucion_proyecto


# -------------------------
# CASOS EXITOSOS
# -------------------------
def test_optimo_mensual():
    resultado = evaluar_ejecucion_proyecto(
        [10, 10, 10], [3000, 3000, 3000], [10, 10, 10], 9000.0, "mensual"
    )
    assert resultado.get("evaluacion") == "Ejecutado óptimamente"
    assert resultado.get("contexto") == "Ejecución mensual del proyecto"


def test_aceptable_por_fisico_anual():
    resultado = evaluar_ejecucion_proyecto(
        [7, 7, 7], [1000, 500, 500], [10, 10, 10], 10000.0, "anual"
    )
    assert resultado.get("evaluacion") == "Ejecución aceptable"
    assert resultado.get("contexto") == "Ejecución anual del proyecto"


def test_aceptable_por_financiero_plurianual():
    resultado = evaluar_ejecucion_proyecto(
        [5, 5, 5], [3000, 3000, 3000], [10, 10, 10], 9000.0, "plurianual"
    )
    assert resultado.get("evaluacion") == "Ejecución aceptable"
    assert resultado.get("contexto") == "Ejecución plurianual del proyecto"


def test_deficiente_ejecucion_anual():
    resultado = evaluar_ejecucion_proyecto(
        [2, 1, 0], [100, 50, 20], [10, 10, 10], 10000.0, "anual"
    )
    assert resultado.get("evaluacion") == "Ejecución deficiente"
    assert resultado.get("contexto") == "Ejecución anual del proyecto"


def test_tipo_programacion_desconocido():
    resultado = evaluar_ejecucion_proyecto(
        [10, 10, 10], [3000, 3000, 3000], [10, 10, 10], 9000.0, "bimensual"
    )
    assert resultado.get("evaluacion") == "Ejecutado óptimamente"
    assert resultado.get("contexto") == "Tipo de programación desconocido"


# -------------------------
# CASOS DE ERROR / VALIDACIÓN
# -------------------------
def test_error_datos_incompletos():
    resultado = evaluar_ejecucion_proyecto(
        [], [], [], 10000.0, "mensual"
    )
    assert resultado.get("error") == "Datos incompletos"


def test_error_longitudes_inconsistentes():
    resultado = evaluar_ejecucion_proyecto(
        [5, 5], [5000, 5000], [10], 10000.0, "anual"
    )
    assert resultado.get("error") == "Longitudes inconsistentes"


def test_error_meta_con_valor_cero():
    resultado = evaluar_ejecucion_proyecto(
        [5, 5, 5], [1000, 1000, 1000], [10, 0, 10], 10000.0, "plurianual"
    )
    assert resultado.get("error") == "Meta inválida en el período 2"


def test_error_presupuesto_total_cero():
    resultado = evaluar_ejecucion_proyecto(
        [5, 5, 5], [1000, 1000, 1000], [10, 10, 10], 0.0, "mensual"
    )
    assert resultado.get("error") == "Presupuesto total inválido"


def test_error_valor_negativo_en_fisico():
    resultado = evaluar_ejecucion_proyecto(
        [5, -1, 5], [1000, 1000, 1000], [10, 10, 10], 10000.0, "anual"
    )
    assert resultado.get("error") == "Valores negativos en el período 2"


def test_error_valor_negativo_en_financiero():
    resultado = evaluar_ejecucion_proyecto(
        [5, 5, 5], [1000, -1000, 1000], [10, 10, 10], 10000.0, "anual"
    )
    assert resultado.get("error") == "Valores negativos en el período 2"
