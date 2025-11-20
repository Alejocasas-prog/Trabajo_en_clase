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


def percent(a: Number, b: Number) -> Number:
    """Calcula el porcentaje b% de a (ej: percent(200, 10) -> 20)."""
    return (a * b) / 100


def _parse_args():
    import argparse

    parser = argparse.ArgumentParser(description="Calculadora básica: realiza operaciones binarias")
    parser.add_argument("op", choices=["add", "sub", "mul", "div"], help="operación a realizar")
    parser.add_argument("a", type=float, help="primer operando")
    parser.add_argument("b", type=float, help="segundo operando")
    return parser.parse_args()


def main():
    args = _parse_args()
    a = args.a
    b = args.b
    try:
        if args.op == "add":
            res = add(a, b)
        elif args.op == "sub":
            res = sub(a, b)
        elif args.op == "mul":
            res = mul(a, b)
        elif args.op == "div":
            res = div(a, b)
        else:
            raise ValueError("Operación desconocida")
    except ValueError as e:
        print(f"Error: {e}")
        raise
    print(res)


if __name__ == "__main__":
    main()
if __name__ == "__main__":
    # Modo rápido: si se ejecuta directamente, imprimimos ejemplo
    print("Calculadora básica: use este archivo como módulo o espere la próxima versión con CLI.")

