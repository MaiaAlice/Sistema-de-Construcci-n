# main.py

import tkinter as tk
from calculos import calcular

def calcular_materiales():
    tipo = tipo_var.get()
    metros = float(entry_metros.get())

    resultado, total = calcular(tipo, metros)

    text_resultado.delete(1.0, tk.END)
    text_resultado.insert(tk.END, f"Tipo de construcción: {tipo}\n")
    text_resultado.insert(tk.END, f"Metros cuadrados: {metros} m²\n\n")

    for mat, datos in resultado.items():
        cantidad, costo = datos
        text_resultado.insert(
            tk.END,
            f"{mat.capitalize()}: {cantidad:.2f} - Costo: Gs. {costo:,.0f}\n"
        )

    text_resultado.insert(tk.END, f"\n💰 COSTO TOTAL: Gs. {total:,.0f}")

# Ventana
root = tk.Tk()
root.title("Sistema de Construcción")
root.geometry("450x450")
root.configure(bg="#FFF3B0")  # amarillo

# Tipo
tipo_var = tk.StringVar(value="Vivienda")
tk.Label(root, text="Tipo de construcción:", bg="#FFF3B0").pack()
tk.OptionMenu(root, tipo_var, "Vivienda", "Edificio").pack()

# Metros
tk.Label(root, text="Metros cuadrados:", bg="#FFF3B0").pack()
entry_metros = tk.Entry(root)
entry_metros.pack()

# Botón
tk.Button(root, text="Calcular", command=calcular_materiales).pack(pady=10)

# Resultado
text_resultado = tk.Text(root, height=15, width=50)
text_resultado.pack()

root.mainloop()