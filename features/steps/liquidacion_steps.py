###########################################################################
# Archivo: liquidacion_steps.py
# Alumno: Anchau Wilmar
# Descripción: Implementación de los pasos definidos en liquidacion.feature
#   utilizando la librería Behave para pruebas BDD.
# TP7 - Gestión de la Calidad del Software - IS3 - FCEQyN UNaM - 2026
###########################################################################

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))

from behave import given, when, then
from scripts.liquidacion import Liquidacion


@given("un empleado con {horas:d} horas trabajadas y {antiguedad:d} años de antigüedad")
def step_given_empleado(context, horas, antiguedad):
    """Define los datos del empleado para el cálculo."""
    context.horas = horas
    context.antiguedad = antiguedad
    context.liquidacion = Liquidacion()


@when("se calcula el sueldo neto")
def step_when_calcular(context):
    """Ejecuta el cálculo completo del sueldo neto."""
    context.resultado = context.liquidacion.calcular_sueldo_empleado(
        context.horas,
        context.antiguedad
    )


@then("el sueldo neto debe ser {esperado:f}")
def step_then_verificar(context, esperado):
    """Verifica que el sueldo neto calculado sea el esperado."""
    assert context.resultado == esperado, (
        f"Esperado: {esperado}, Obtenido: {context.resultado}"
    )
