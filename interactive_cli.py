#!/usr/bin/env python3
"""Pequeña interfaz interactiva para la calculadora.
Formato de entrada: <operación> <a> <b>
Operaciones: add, sub, mul, div, percent
Escribe 'exit' o 'quit' para salir.
"""
from calculator import add, sub, mul, div, percent

ops = {
    "add": add,
    "sub": sub,
    "mul": mul,
    "div": div,
    "percent": percent,
}


def main():
    print("Calculadora interactiva. Escribe: op a b  (ej: add 2 3)")
    print("Operaciones: add, sub, mul, div, percent. Escribe 'exit' para salir.")
    while True:
        try:
            line = input('> ').strip()
        except EOFError:
            break
        if not line:
            continue
        if line.lower() in ('exit', 'quit'):
            break
        parts = line.split()
        if len(parts) != 3:
            print("Entrada inválida. Usa: op a b")
            continue
        op, a_str, b_str = parts
        if op not in ops:
            print(f"Operación desconocida: {op}")
            continue
        try:
            a = float(a_str)
            b = float(b_str)
        except ValueError:
            print("Operandos inválidos. Usa números.")
            continue
        try:
            res = ops[op](a, b)
        except Exception as e:
            print(f"Error: {e}")
            continue
        print(res)


if __name__ == '__main__':
    main()
