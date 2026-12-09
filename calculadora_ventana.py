import tkinter as tk
from tkinter import messagebox
import math
def sumar():
    num1=float(caja_num1.get())
    num2=float(caja_num2.get())
    resultado=num1+num2
    messagebox.showinfo("la suma w", f'Resultado: {resultado}')
def restar():
    num1=float(caja_num1.get())
    num2=float(caja_num2.get())
    resultado=num1-num2
    messagebox.showinfo("la resta w", f'Resultado: {resultado}')
def multiplicar():
    num1=float(caja_num1.get())
    num2=float(caja_num2.get())
    resultado=num1*num2
    messagebox.showinfo("la multiplicación w", f'Resultado: {resultado}')
def dividir():
    num1=float(caja_num1.get())
    num2=float(caja_num2.get())
    resultado=num1/num2
    messagebox.showinfo("la división w", f'Resultado: {resultado}')
def raiz():
    num1=float(caja_num1.get())
    resultado=math.sqrt(num1)
    messagebox.showinfo("la raíz w", f'Resultado: {resultado}')

# Crear ventana
ventana=tk.Tk()
ventana.title("Calculadora")
etiqueta=tk.Label(ventana, text="Número 1")
etiqueta.grid(row=0, column=0, padx=5, pady=2)
etiqueta=tk.Label(ventana, text="Número 2")
etiqueta.grid(row=0, column=1, padx=5, pady=2)

# Crear entradas de texto
caja_num1=tk.Entry(ventana, width=20)
caja_num1.grid(row=1, column=0, padx=10, pady=10)
caja_num2=tk.Entry(ventana, width=20)
caja_num2.grid(row=1, column=1, padx=10, pady=10)

# Crear botones de operaciones
boton_sumar=tk.Button(ventana, text="Sumar", width=10, command=sumar)
boton_sumar.grid(row=2, column=0, padx=5, pady=5)
boton_restar=tk.Button(ventana, text="Restar", width=10, command=restar)
boton_restar.grid(row=2, column=1, padx=5, pady=5)
boton_multiplicar=tk.Button(ventana, text="Multiplicar", width=10, command=multiplicar)
boton_multiplicar.grid(row=3, column=0, padx=5, pady=5)
boton_division=tk.Button(ventana, text="División", width=10, command=dividir)
boton_division.grid(row=3, column=1, padx=5, pady=5)
boton_raiz=tk.Button(ventana, text="Raíz cuadrada", width=10, command=raiz)
boton_raiz.grid(row=4, column=0, padx=5, pady=5)

# Iniciar la interfaz gráfica
ventana.mainloop()