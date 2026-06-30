###########################################################################
# Archivo: test_u_wilmar.py
# Alumno: Anchau Wilmar
# Descripción: Pruebas unitarias propias para la clase Liquidacion.
#   Se prueba cada método de forma aislada, validando valores
#   esperados y casos límite.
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


@pytest.fixture
def empleado_custom():
    """Instancia de Liquidacion con parámetros personalizados."""
    return Liquidacion(
        p_valor_hora=60000,
        p_pct_bonificacion=10,
        p_pct_retenciones=12,
        p_pct_obra_social=4
    )


# -----------------------------------------------------------------------
# Tests de inicialización / valores por defecto
# -----------------------------------------------------------------------

def test_valores_por_defecto(empleado):
    """Verifica que la instancia se cree con los valores por defecto correctos."""
    assert empleado.valor_hora == 55000
    assert empleado.pct_bonificacion == 8
    assert empleado.pct_retenciones == 11
    assert empleado.pct_obraSocial == 3


def test_valores_custom(empleado_custom):
    """Verifica que se puedan configurar valores personalizados al instanciar."""
    assert empleado_custom.valor_hora == 60000
    assert empleado_custom.pct_bonificacion == 10
    assert empleado_custom.pct_retenciones == 12
    assert empleado_custom.pct_obraSocial == 4


# -----------------------------------------------------------------------
# Tests unitarios: calcular_sueldo_basico
# -----------------------------------------------------------------------

def test_basico_40_horas(empleado):
    """Sueldo básico para 40 horas: 40 * 55000 = 2.200.000"""
    assert empleado.calcular_sueldo_basico(40) == 2200000.00


def test_basico_20_horas(empleado):
    """Sueldo básico para 20 horas: 20 * 55000 = 1.100.000"""
    assert empleado.calcular_sueldo_basico(20) == 1100000.00


def test_basico_0_horas(empleado):
    """Sueldo básico con 0 horas debe ser 0."""
    assert empleado.calcular_sueldo_basico(0) == 0.00


def test_basico_string_horas(empleado):
    """El método convierte string numérico a int correctamente."""
    assert empleado.calcular_sueldo_basico("40") == 2200000.00


# -----------------------------------------------------------------------
# Tests unitarios: calcular_sueldo_bruto (tramos de antigüedad)
# -----------------------------------------------------------------------

@pytest.mark.parametrize("basico, antiguedad, esperado", [
    (2200000.00, 1,  2596000.00),   # < 5 años  → +10%
    (2200000.00, 4,  2596000.00),   # < 5 años  → +10%
    (2200000.00, 5,  2816000.00),   # 5-9 años  → +20%
    (2200000.00, 9,  2816000.00),   # 5-9 años  → +20%
    (2200000.00, 10, 3036000.00),   # 10-19 años → +30%
    (2200000.00, 19, 3036000.00),   # 10-19 años → +30%
    (2200000.00, 20, 3256000.00),   # >= 20 años → +40%
    (2200000.00, 30, 3256000.00),   # >= 20 años → +40%
])
def test_bruto_tramos_antiguedad(empleado, basico, antiguedad, esperado):
    """Verifica el cálculo del bruto en cada tramo de antigüedad."""
    assert empleado.calcular_sueldo_bruto(basico, antiguedad) == esperado


# -----------------------------------------------------------------------
# Tests unitarios: calcular_sueldo_neto
# -----------------------------------------------------------------------

def test_neto_descuenta_retenciones_y_obra_social(empleado):
    """Neto = bruto - 11% retenciones - 3% obra social = bruto * 0.86"""
    bruto = 2596000.00
    esperado = round(bruto * 0.86, 2)
    assert empleado.calcular_sueldo_neto(bruto) == esperado


def test_neto_con_bruto_cero(empleado):
    """Si el bruto es 0, el neto también debe ser 0."""
    assert empleado.calcular_sueldo_neto(0) == 0.00


def test_neto_custom(empleado_custom):
    """Neto con parámetros custom: bruto - 12% - 4% = bruto * 0.84"""
    bruto = 3000000.00
    esperado = round(bruto * 0.84, 2)
    assert empleado_custom.calcular_sueldo_neto(bruto) == esperado
