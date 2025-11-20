#!/usr/bin/env python3
"""Calculadora con interfaz gráfica mejorada usando Tkinter.

Mejoras: diseño más agradable, fuente grande, botones tipo calculadora,
historial de operaciones y controles de borrado.
"""

import tkinter as tk
from tkinter import ttk, messagebox, font
from calculator import add, sub, mul, div, percent


class NiceGUICalc(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Calculadora - Taller")
        self.configure(padx=12, pady=12)
        self.resizable(False, False)

        # Estilos
        default_font = font.nametofont("TkDefaultFont")
        default_font.configure(size=11)
        self.big_font = font.Font(size=16, weight="bold")
        self.small_font = font.Font(size=10)

        self._build_ui()

    def _build_ui(self):
        main = ttk.Frame(self)
        main.grid()

        # Display
        display_frame = ttk.Frame(main)
        display_frame.grid(row=0, column=0, sticky="ew")

        ttk.Label(display_frame, text="Operando A:", font=self.small_font).grid(row=0, column=0, sticky="w")
        self.a_var = tk.StringVar()
        self.entry_a = ttk.Entry(display_frame, textvariable=self.a_var, width=18, font=self.big_font)
        self.entry_a.grid(row=1, column=0, padx=(0,8))

        ttk.Label(display_frame, text="Operando B:", font=self.small_font).grid(row=0, column=1, sticky="w")
        self.b_var = tk.StringVar()
        self.entry_b = ttk.Entry(display_frame, textvariable=self.b_var, width=18, font=self.big_font)
        self.entry_b.grid(row=1, column=1)

        # Resultado grande
        res_frame = ttk.Frame(main)
        res_frame.grid(row=1, column=0, pady=(10, 0), sticky="ew")
        ttk.Label(res_frame, text="Resultado:", font=self.small_font).grid(row=0, column=0, sticky="w")
        self.result_var = tk.StringVar(value="")
        self.result_label = ttk.Label(res_frame, textvariable=self.result_var, font=self.big_font, foreground="#0c6bdb")
        self.result_label.grid(row=1, column=0, sticky="w")

        # Botones principales
        buttons = [
            ("+", 'add'), ("-", 'sub'), ("×", 'mul'), ("÷", 'div'), ("%", 'percent')
        ]

        btn_frame = ttk.Frame(main)
        btn_frame.grid(row=2, column=0, pady=(12,0))

        for i, (label, op) in enumerate(buttons):
            b = ttk.Button(btn_frame, text=label, command=lambda o=op: self._calc(o), width=6)
            b.grid(row=0, column=i, padx=6)

        # Teclado numérico
        pad = ttk.Frame(main)
        pad.grid(row=3, column=0, pady=(12,0))
        keys = [
            ['7','8','9'], ['4','5','6'], ['1','2','3'], ['0','.','C']
        ]
        for r, row in enumerate(keys):
            for c, key in enumerate(row):
                btn = ttk.Button(pad, text=key, command=lambda k=key: self._on_key(k), width=6)
                btn.grid(row=r, column=c, padx=4, pady=4)

        # Acciones adicionales y historial
        bottom = ttk.Frame(main)
        bottom.grid(row=4, column=0, pady=(12,0), sticky="ew")

        ttk.Button(bottom, text="Limpiar", command=self._clear_all).grid(row=0, column=0, padx=(0,8))
        ttk.Button(bottom, text="Copiar Resultado", command=self._copy_result).grid(row=0, column=1)

        hist_label = ttk.Label(bottom, text="Historial:", font=self.small_font)
        hist_label.grid(row=1, column=0, columnspan=2, sticky="w", pady=(8,0))

        self.history = tk.Text(bottom, width=46, height=6, state='disabled', wrap='none')
        self.history.grid(row=2, column=0, columnspan=2, pady=(4,0))

        # Bindings
        self.entry_a.focus()
        self.bind('<Return>', lambda e: self._calc('add'))

    def _on_key(self, key):
        # Inserta en el campo con foco
        widget = self.focus_get()
        if key == 'C':
            self._clear_entry(widget)
            return
        if isinstance(widget, ttk.Entry) or widget == self.entry_a or widget == self.entry_b:
            try:
                widget.insert('end', key)
            except Exception:
                pass

    def _clear_entry(self, widget):
        try:
            widget.delete(0, 'end')
        except Exception:
            pass

    def _clear_all(self):
        self.a_var.set('')
        self.b_var.set('')
        self.result_var.set('')

    def _copy_result(self):
        res = self.result_var.get()
        if res:
            self.clipboard_clear()
            self.clipboard_append(res)
            messagebox.showinfo('Copiado', 'Resultado copiado al portapapeles')

    def _get_operands(self):
        try:
            a = float(self.a_var.get())
            b = float(self.b_var.get())
            return a, b
        except ValueError:
            messagebox.showerror('Entrada inválida', 'Los operandos deben ser números.')
            raise

    def _calc(self, op: str):
        try:
            a, b = self._get_operands()
        except Exception:
            return
        try:
            if op == 'add':
                res = add(a, b)
                op_symbol = '+'
            elif op == 'sub':
                res = sub(a, b)
                op_symbol = '-'
            elif op == 'mul':
                res = mul(a, b)
                op_symbol = '×'
            elif op == 'div':
                res = div(a, b)
                op_symbol = '÷'
            elif op == 'percent':
                res = percent(a, b)
                op_symbol = '%'
            else:
                raise ValueError('Operación desconocida')
        except Exception as e:
            messagebox.showerror('Error', str(e))
            return

        # Formatear resultado
        if isinstance(res, float) and res.is_integer():
            text_res = str(int(res))
        else:
            text_res = str(res)

        self.result_var.set(text_res)
        # Añadir al historial
        self._append_history(f"{a} {op_symbol} {b} = {text_res}")

    def _append_history(self, line: str):
        self.history.configure(state='normal')
        self.history.insert('end', line + '\n')
        self.history.see('end')
        self.history.configure(state='disabled')


def main():
    app = NiceGUICalc()
    app.mainloop()


if __name__ == '__main__':
    main()
