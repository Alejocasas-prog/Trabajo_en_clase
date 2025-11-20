#!/usr/bin/env python3
"""GUI simple para la calculadora del taller usando Tkinter.

Operaciones soportadas: add, sub, mul, div, percent
Ejecutar: python3 gui_calculator.py
"""

import tkinter as tk
from tkinter import ttk, messagebox
from calculator import add, sub, mul, div, percent


class GUICalc(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Calculadora - Taller Git/GitHub")
        self.resizable(False, False)
        self._build()

    def _build(self):
        frm = ttk.Frame(self, padding=12)
        frm.grid()

        ttk.Label(frm, text="Operando A:").grid(column=0, row=0, sticky="w")
        self.a_var = tk.StringVar()
        ttk.Entry(frm, width=20, textvariable=self.a_var).grid(column=1, row=0)

        ttk.Label(frm, text="Operando B:").grid(column=0, row=1, sticky="w")
        self.b_var = tk.StringVar()
        ttk.Entry(frm, width=20, textvariable=self.b_var).grid(column=1, row=1)

        btns = ttk.Frame(frm)
        btns.grid(column=0, row=2, columnspan=2, pady=(8, 0))

        ttk.Button(btns, text="Add", command=lambda: self._calc('add')).grid(column=0, row=0, padx=4)
        ttk.Button(btns, text="Sub", command=lambda: self._calc('sub')).grid(column=1, row=0, padx=4)
        ttk.Button(btns, text="Mul", command=lambda: self._calc('mul')).grid(column=2, row=0, padx=4)
        ttk.Button(btns, text="Div", command=lambda: self._calc('div')).grid(column=3, row=0, padx=4)
        ttk.Button(btns, text="Percent", command=lambda: self._calc('percent')).grid(column=4, row=0, padx=4)

        ttk.Label(frm, text="Resultado:").grid(column=0, row=3, sticky="w", pady=(8,0))
        self.result_var = tk.StringVar(value="")
        ttk.Label(frm, textvariable=self.result_var, foreground="blue").grid(column=1, row=3, sticky="w", pady=(8,0))

        # Bind Enter key to perform add by default
        self.bind('<Return>', lambda e: self._calc('add'))

    def _get_operands(self):
        try:
            a = float(self.a_var.get())
            b = float(self.b_var.get())
            return a, b
        except ValueError:
            messagebox.showerror("Entrada inválida", "Los operandos deben ser números.")
            raise

    def _calc(self, op: str):
        try:
            a, b = self._get_operands()
        except Exception:
            self.result_var.set("")
            return

        try:
            if op == 'add':
                res = add(a, b)
            elif op == 'sub':
                res = sub(a, b)
            elif op == 'mul':
                res = mul(a, b)
            elif op == 'div':
                res = div(a, b)
            elif op == 'percent':
                res = percent(a, b)
            else:
                raise ValueError('Operación desconocida')
        except Exception as e:
            # Mostrar mensaje amigable y dejar resultado vacío
            messagebox.showerror("Error", str(e))
            self.result_var.set("")
            return

        # Mostrar resultado formateado
        if isinstance(res, float) and res.is_integer():
            self.result_var.set(str(int(res)))
        else:
            self.result_var.set(str(res))


def main():
    app = GUICalc()
    app.mainloop()


if __name__ == '__main__':
    main()
