###########################################################################
# Archivo: test_i_wilmar.py
# Alumno: Anchau Wilmar
# Descripción: Pruebas de integración propias para el circuito completo
#   de liquidación de sueldos: básico → bruto → neto.
#   Se valida que el método integral calcular_sueldo_empleado() sea
#   consistente con la ejecución paso a paso de cada método.
# TP7 - Gestión de la Calidad del Software - IS3 - FCEQyN UNaM - 2026
###########################################################################

import pytest
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from scripts.liquidacion import Liquidacion


@pytest.fixture
def empleado():
    """Instancia estándar de Liquidacion con valores por defecto."""
    return Liquidacion()


# -----------------------------------------------------------------------
# Integración: consistencia entre método integral y paso a paso
# -----------------------------------------------------------------------

@pytest.mark.parametrize("horas, antiguedad, neto_esperado", [
    (40,  2, 2232560.00),   # antigüedad < 5   → +10% antigüedad
    (40,  7, 2421760.00),   # antigüedad 5-9   → +20% antigüedad
    (40, 15, 2610960.00),   # antigüedad 10-19 → +30% antigüedad
    (40, 25, 2800160.00),   # antigüedad >= 20 → +40% antigüedad
    (20,  3, 1116280.00),   # 20 hs, antigüedad < 5
    (80,  5, 4843520.00),   # 80 hs, antigüedad 5-9
])
def test_flujo_completo_consistente(empleado, horas, antiguedad, neto_esperado):
    """
    Prueba de integración del circuito: básico → bruto → neto.
    Verifica que:
    1. calcular_sueldo_empleado() coincide con la ejecución paso a paso.
    2. El resultado final coincide con el valor esperado conocido.
    """
    # Ejecución integral (método que encadena los 3 pasos internamente)
    neto_integral = empleado.calcular_sueldo_empleado(horas, antiguedad)

    # Ejecución paso a paso
    basico = empleado.calcular_sueldo_basico(horas)
    bruto  = empleado.calcular_sueldo_bruto(basico, antiguedad)
    neto_pasos = empleado.calcular_sueldo_neto(bruto)

    # Consistencia interna
    assert neto_integral == neto_pasos, (
        f"Inconsistencia: método integral dio {neto_integral}, "
        f"paso a paso dio {neto_pasos}"
    )
    # Valor esperado
    assert neto_integral == neto_esperado, (
        f"Valor incorrecto para {horas}hs / {antiguedad} años: "
        f"esperado {neto_esperado}, obtenido {neto_integral}"
    )


# -----------------------------------------------------------------------
# Integración: comportamiento con parámetros personalizados
# -----------------------------------------------------------------------

def test_flujo_completo_con_parametros_custom():
    """
    Verifica el circuito completo con una instancia de Liquidacion
    configurada con parámetros distintos a los valores por defecto.
    """
    liq = Liquidacion(
        p_valor_hora=70000,
        p_pct_bonificacion=10,
        p_pct_retenciones=12,
        p_pct_obra_social=4
    )
    horas = 40
    antiguedad = 8  # tramo 5-9 → +20%

    basico = liq.calcular_sueldo_basico(horas)   # 40 * 70000 = 2.800.000
    bruto  = liq.calcular_sueldo_bruto(basico, antiguedad)
    neto   = liq.calcular_sueldo_neto(bruto)
    total  = liq.calcular_sueldo_empleado(horas, antiguedad)

    assert basico == 2800000.00
    assert total == neto  # consistencia integral vs paso a paso
    assert total > 0


# -----------------------------------------------------------------------
# Integración: propiedad de orden - mismo empleado distintas antigüedades
# -----------------------------------------------------------------------

def test_mayor_antiguedad_mayor_sueldo(empleado):
    """
    A igualdad de horas trabajadas, mayor antigüedad debe producir
    mayor sueldo neto (propiedad de orden del sistema).
    """
    horas = 40
    neto_2  = empleado.calcular_sueldo_empleado(horas, 2)
    neto_7  = empleado.calcular_sueldo_empleado(horas, 7)
    neto_15 = empleado.calcular_sueldo_empleado(horas, 15)
    neto_25 = empleado.calcular_sueldo_empleado(horas, 25)

    assert neto_2 < neto_7 < neto_15 < neto_25
