"""Calculadora básica
Funciones: add, sub, mul, div
Incluye validación simple y una interfaz CLI mínima.
"""

from typing import Union

Number = Union[int, float]


def add(a: Number, b: Number) -> Number:
    return a + b


def sub(a: Number, b: Number) -> Number:
    return a - b


# (multiplicación y división se agregan en commits posteriores)


if __name__ == "__main__":
    # Modo rápido: si se ejecuta directamente, imprimimos ejemplo
    print("Calculadora básica: use este archivo como módulo o espere la próxima versión con CLI.")
