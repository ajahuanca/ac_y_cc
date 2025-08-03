# Análisis de Cobertura y Complejidad del Código

## Contexto General

En entornos de desarrollo ágil, es esencial garantizar que las entregas iterativas mantengan alta calidad. Para ello, analizamos la cobertura de pruebas y la complejidad ciclomática del código, permitiendo detectar áreas de bajo testeo o riesgo de mantenimiento. Este práctico se basa en un caso realista: **evaluar el desempeño físico y financiero de proyectos de inversión pública**, considerando programaciones **mensuales, anuales y plurianuales**.

---

## Objetivos

- Medir la cobertura de pruebas unitarias usando herramientas automáticas.
- Evaluar la complejidad estructural de una función con herramientas estáticas.
- Relacionar los hallazgos con la mantenibilidad y calidad del software.
- Aplicar buenas prácticas de desarrollo ágil: pruebas tempranas, feedback continuo y refactorización basada en métricas.

---

## Funcionalidad Evaluada

### Función: `evaluar_ejecucion_proyecto(...)`

```python
def evaluar_ejecucion_proyecto(
    ejecucion_fisica, ejecucion_financiera,
    metas_programadas, presupuesto_total, tipo_programacion
) -> dict:
    ...
```

### Propósito:

Evaluar el cumplimiento físico y financiero de un proyecto público según su tipo de programación, con lógica diferenciada para los tipos mensual, anual o plurianual.

---

## Casos de Prueba

Las pruebas fueron diseñadas en **pytest**, agrupadas por:

* Casos exitosos (óptimo, aceptable, deficiente)
* Casos con validaciones fallidas o errores esperados
Ver archivo **tests/test_evaluar_ejecucion_proyecto.py** para detalle por función.

### Tabla resumen de casos de prueba

| Nº  | Entradas relevantes           | Condición               | Resultado esperado    |
| --- | ----------------------------- | ----------------------- | --------------------- |
| 1   | (\[10,10,10], ..., 'mensual') | Ejecución óptima        | Ejecutado óptimamente |
| 2   | (\[7,7,7], ..., 'anual')      | Físico aceptable        | Ejecución aceptable   |
| 3   | (\[5,5,5], ..., 'plurianual') | Financiero aceptable    | Ejecución aceptable   |
| 4   | (\[2,1,0], ..., 'anual')      | Bajo desempeño          | Ejecución deficiente  |
| 5   | ..., 'bimensual'              | Tipo desconocido        | Ejecutado óptimamente |
| ... | ...                           | Validaciones de errores | error: descripción    |

```
pip install pytest
pytest tests/test_evaluar_ejecucion_proyecto -v --durations=0
```

---

## Cobertura de código

Herramienta usada: **coverage**
Comandos:

```
pip install coverage
coverage run --source=app -m pytest
coverage report -m
coverage html  # reporte visual
```

Resultado obtenido:
```
Name                                   Stmts   Miss  Cover   Missing
--------------------------------------------------------------------
app/evaluar_ejecucion_proyecto.py        38      0   100%   -
```

---

## Complejidad Ciclomática

Análisis Automático (con **radon**)

```
pip install radon
radon cc app/evaluar_ejecucion_proyecto.py -a
```
Resultado:
```
app/evaluar_ejecucion_proyecto.py
    F 2:0 evaluar_ejecucion_proyecto - C (19.0)
```

---

## Reflexión Final

| Aspecto            | Evaluación                                                                                          |
| ------------------ | --------------------------------------------------------------------------------------------------- |
| Cobertura          | Excelente (100%). Cobertura completa de decisiones y errores.                                       |
| Complejidad        | Legible y mantenible, pero requiere modularidad futura y refactorización.                         |
| Calidad del código | Clara, bien documentada y robusta. Las validaciones cubren errores comunes.                         |
| Recomendaciones    | Separar lógica de validación, mejorar manejo de errores con excepciones, usar funciones auxiliares. |


---

## Conclusión

Este análisis permitió validar no solo la funcionalidad de la función evaluar_ejecucion_proyecto, sino también su robustez, legibilidad y mantenibilidad. En un contexto ágil, estas métricas ayudan a decidir cuándo refactorizar, qué testear y cómo crecer sin perder calidad.

*Incorporar análisis de cobertura y complejidad en cada sprint mejora la sostenibilidad del producto en el tiempo.*