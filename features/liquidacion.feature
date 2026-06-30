# ###########################################################################
# Archivo: liquidacion.feature
# Alumno: Anchau Wilmar
# Descripción: Escenarios BDD en formato Gherkin para el cálculo del
#   sueldo neto de un empleado, usando el formalismo Gherkin y la
#   librería Behave (equivalente Python de Cucumber).
# TP7 - Gestión de la Calidad del Software - IS3 - FCEQyN UNaM - 2026
###########################################################################

Feature: Liquidación de sueldo de empleados
  Como área de recursos humanos
  Quiero calcular el sueldo neto de un empleado
  Para realizar los pagos correctamente según horas trabajadas y antigüedad

  Scenario: Empleado con poca antigüedad trabaja jornada completa
    Given un empleado con 40 horas trabajadas y 2 años de antigüedad
    When se calcula el sueldo neto
    Then el sueldo neto debe ser 2232560.00

  Scenario: Empleado con antigüedad media trabaja jornada completa
    Given un empleado con 40 horas trabajadas y 7 años de antigüedad
    When se calcula el sueldo neto
    Then el sueldo neto debe ser 2421760.00

  Scenario: Empleado con alta antigüedad trabaja jornada completa
    Given un empleado con 40 horas trabajadas y 15 años de antigüedad
    When se calcula el sueldo neto
    Then el sueldo neto debe ser 2610960.00

  Scenario: Empleado con máxima antigüedad trabaja jornada completa
    Given un empleado con 40 horas trabajadas y 25 años de antigüedad
    When se calcula el sueldo neto
    Then el sueldo neto debe ser 2800160.00

  Scenario: Empleado trabaja media jornada
    Given un empleado con 20 horas trabajadas y 3 años de antigüedad
    When se calcula el sueldo neto
    Then el sueldo neto debe ser 1116280.00
