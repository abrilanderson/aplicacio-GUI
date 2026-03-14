# This is a sample Python script.

# Press Ctrl+F5 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.


# Importamos la librería Tkinter para crear la interfaz gráfica
import tkinter as tk

# Creamos la ventana principal
ventana = tk.Tk()
ventana.title("Aplicación de Lista de Datos")
ventana.geometry("400x300")


# -----------------------------
# Función para agregar datos
# -----------------------------
def agregar_dato():
    dato = entrada_texto.get()  # Obtener lo que escribió el usuario

    # Verificamos que el campo no esté vacío
    if dato != "":
        lista_datos.insert(tk.END, dato)  # Agregamos el dato a la lista
        entrada_texto.delete(0, tk.END)  # Limpiamos el campo de texto


# -----------------------------
# Función para limpiar datos
# -----------------------------
def limpiar_datos():
    # Borra el elemento seleccionado de la lista
    seleccion = lista_datos.curselection()

    if seleccion:
        lista_datos.delete(seleccion)
    else:
        # Si no hay selección, limpia toda la lista
        lista_datos.delete(0, tk.END)


# -----------------------------
# Componentes de la interfaz
# -----------------------------

# Etiqueta
etiqueta = tk.Label(ventana, text="Ingrese un dato:")
etiqueta.pack(pady=5)

# Campo de texto
entrada_texto = tk.Entry(ventana, width=30)
entrada_texto.pack(pady=5)

# Botón agregar
boton_agregar = tk.Button(ventana, text="Agregar", command=agregar_dato)
boton_agregar.pack(pady=5)

# Lista para mostrar datos
lista_datos = tk.Listbox(ventana, width=40, height=10)
lista_datos.pack(pady=10)

# Botón limpiar
boton_limpiar = tk.Button(ventana, text="Limpiar", command=limpiar_datos)
boton_limpiar.pack(pady=5)

# Ejecutamos la aplicación
ventana.mainloop()
