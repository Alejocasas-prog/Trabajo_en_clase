"""Calculadora básica
Funciones: add, sub, mul, div
Incluye validación simple y una interfaz CLI mínima.
"""

from typing import Union

Number = Union[int, float]


def add(a: Number, b: Number) -> Number:
    return a + b



    return a * b


def div(a: Number, b: Number) -> Number:
    """Divide a entre b; lanza ValueError si b es 0."""
    if b == 0:
        raise ValueError("Division por cero")
    return a / b


if __name__ == "__main__":
    # Modo rápido: si se ejecuta directamente, imprimimos ejemplo
    print("Calculadora básica: funciones add, sub, mul, div. Importa el módulo o usa la próxima versión con CLI.")
if __name__ == "__main__":
    # Modo rápido: si se ejecuta directamente, imprimimos ejemplo
    print("Calculadora básica: use este archivo como módulo o espere la próxima versión con CLI.")

