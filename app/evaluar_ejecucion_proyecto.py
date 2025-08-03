def evaluar_ejecucion_proyecto(ejecucion_fisica, ejecucion_financiera, metas_programadas,
                               presupuesto_total, tipo_programacion) -> dict:
    """
    Evalúa el desempeño de un proyecto en función de su ejecución física y financiera, diferenciando programación mensual, anual y plurianual.
        :param ejecucion_fisica: Lista de actividades realizadas por período (int).
        :param ejecucion_financiera: Lista de montos ejecutados por período (float).
        :param metas_programadas: Lista de metas físicas planificadas por período (int).
        :param presupuesto_total: Monto total del proyecto (float).
        :param tipo_programacion: 'mensual', 'anual' o 'plurianual'.
        :return: Dict con porcentajes de ejecución y evaluación general.
    """
    if not ejecucion_fisica or not ejecucion_financiera or not metas_programadas:
        return {"error": "Datos incompletos"}

    if len(ejecucion_fisica) != len(metas_programadas) or len(ejecucion_financiera) != len(metas_programadas):
        return {"error": "Longitudes inconsistentes"}

    for i in range(len(metas_programadas)):
        if metas_programadas[i] <= 0:
            return {"error": f"Meta inválida en el período {i + 1}"}
        if ejecucion_fisica[i] < 0 or ejecucion_financiera[i] < 0:
            return {"error": f"Valores negativos en el período {i + 1}"}

    if presupuesto_total <= 0:
        return {"error": "Presupuesto total inválido"}

    total_fisico = 0
    total_financiero = 0
    total_meta = 0
    index = 0

    while index < len(ejecucion_fisica):
        total_fisico += ejecucion_fisica[index]
        total_financiero += ejecucion_financiera[index]
        total_meta += metas_programadas[index]
        index += 1

    porcentaje_fisico = round((total_fisico / total_meta) * 100, 2)
    porcentaje_financiero = round((total_financiero / presupuesto_total) * 100, 2)

    match tipo_programacion:
        case "mensual":
            contexto = "Ejecución mensual del proyecto"
        case "anual":
            contexto = "Ejecución anual del proyecto"
        case "plurianual":
            contexto = "Ejecución plurianual del proyecto"
        case _:
            contexto = "Tipo de programación desconocido"

    if porcentaje_fisico >= 90 and porcentaje_financiero >= 90:
        evaluacion = "Ejecutado óptimamente"
    elif porcentaje_fisico >= 70 or porcentaje_financiero >= 70:
        evaluacion = "Ejecución aceptable"
    else:
        evaluacion = "Ejecución deficiente"

    return {
        "contexto": contexto,
        "porcentaje_fisico": porcentaje_fisico,
        "porcentaje_financiero": porcentaje_financiero,
        "evaluacion": evaluacion
    }
