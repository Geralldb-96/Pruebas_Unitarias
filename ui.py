import tkinter as tk
from tkinter import messagebox
from calculadora import (  # Importamos la lógica
    sumar, restar, dividir,
    seno, coseno, tangente,
    arcseno, arccoseno, arctangente,
    log_base10, log_natural,
    potencia, raiz_cuadrada, raiz_enesima,
    factorial, inverso,
    seno_h, coseno_h, tangente_h,
    combinatoria, obtener_pi
)

# --- Diccionario de operaciones ---
operaciones = {
    "Sumar (a+b)": ("dos", sumar, ["Número A", "Número B"]),
    "Restar (a-b)": ("dos", restar, ["Número A", "Número B"]),
    "Dividir (a/b)": ("dos", dividir, ["Dividendo", "Divisor"]),
    "Seno": ("uno", seno, ["Ángulo (grados)"]),
    "Coseno": ("uno", coseno, ["Ángulo (grados)"]),
    "Tangente": ("uno", tangente, ["Ángulo (grados)"]),
    "Arcseno": ("uno", arcseno, ["Valor entre -1 y 1"]),
    "Arccoseno": ("uno", arccoseno, ["Valor entre -1 y 1"]),
    "Arctangente": ("uno", arctangente, ["Valor"]),
    "Log base 10": ("uno", log_base10, ["Número > 0"]),
    "Log natural (ln)": ("uno", log_natural, ["Número > 0"]),
    "x^y": ("dos", potencia, ["Base", "Exponente"]),
    "Raíz cuadrada": ("uno", raiz_cuadrada, ["Número >= 0"]),
    "Raíz enésima (x^(1/n))": ("dos", raiz_enesima, ["Radicando", "Índice (n)"]),
    "Factorial": ("uno", factorial, ["Entero >= 0"]),
    "Inverso (1/x)": ("uno", inverso, ["Número distinto de 0"]),
    "Seno hiperbólico": ("uno", seno_h, ["Valor"]),
    "Coseno hiperbólico": ("uno", coseno_h, ["Valor"]),
    "Tangente hiperbólica": ("uno", tangente_h, ["Valor"]),
    "Combinatoria nCr": ("dos", combinatoria, ["n (entero)", "r (entero)"]),
    "Número Pi (π)": ("cero", obtener_pi, [])
}

# --- Variables dinámicas ---
entry_vars = {}

# --- Actualizar casillas dinámicamente ---
def actualizar_campos(event=None):
    for widget in frame_inputs.winfo_children():
        widget.destroy()

    tipo, _, etiquetas = operaciones[opcion.get()]
    entry_vars.clear()

    if tipo == "uno":
        tk.Label(frame_inputs, text=etiquetas[0]).pack()
        entry_vars["a"] = tk.Entry(frame_inputs)
        entry_vars["a"].pack()

    elif tipo == "dos":
        tk.Label(frame_inputs, text=etiquetas[0]).pack()
        entry_vars["a"] = tk.Entry(frame_inputs)
        entry_vars["a"].pack()

        tk.Label(frame_inputs, text=etiquetas[1]).pack()
        entry_vars["b"] = tk.Entry(frame_inputs)
        entry_vars["b"].pack()

    elif tipo == "cero":
        tk.Label(frame_inputs, text="No se requieren valores.").pack()

# --- Calcular resultado ---
def calcular():
    try:
        tipo, funcion, _ = operaciones[opcion.get()]

        if tipo == "uno":
            a = float(entry_vars["a"].get())
            resultado = funcion(a)
        elif tipo == "dos":
            a = float(entry_vars["a"].get())
            b = float(entry_vars["b"].get())
            resultado = funcion(a, b)
        elif tipo == "cero":
            resultado = funcion()

        lbl_resultado.config(text=f"Resultado: {resultado}")

    except Exception as e:
        messagebox.showerror("Error", str(e))

# --- Interfaz gráfica ---
root = tk.Tk()
root.title("Calculadora Científica")
root.geometry("420x550")

# Selector de operación
opcion = tk.StringVar(root)
opcion.set(list(operaciones.keys())[0])

tk.Label(root, text="Seleccione una operación:").pack(pady=5)
menu = tk.OptionMenu(root, opcion, *operaciones.keys(), command=actualizar_campos)
menu.pack()

# Frame dinámico para inputs
frame_inputs = tk.Frame(root)
frame_inputs.pack(pady=10)

# Botón calcular
tk.Button(root, text="Calcular", command=calcular).pack(pady=10)

# Resultado
lbl_resultado = tk.Label(root, text="Resultado: ")
lbl_resultado.pack(pady=20)

# Inicializa casillas según la primera opción
actualizar_campos()

# Ejecutar interfaz
root.mainloop()
