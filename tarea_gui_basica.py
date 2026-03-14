import tkinter as tk
from tkinter import messagebox

# Función para agregar estudiantes a la lista
def agregar_estudiante():
    estudiante = entrada.get().strip()

    if estudiante == "":
        messagebox.showwarning("Campo vacío", "Por favor, ingrese el nombre de un estudiante.")
    else:
        lista_estudiantes.insert(tk.END, estudiante)
        entrada.delete(0, tk.END)

# Función para limpiar el campo de texto
def limpiar_campo():
    entrada.delete(0, tk.END)

# Función para eliminar el estudiante seleccionado
def eliminar_estudiante():
    seleccion = lista_estudiantes.curselection()

    if seleccion:
        lista_estudiantes.delete(seleccion)
    else:
        messagebox.showwarning("Sin selección", "Seleccione un estudiante para eliminar.")

# Evento para agregar estudiante al presionar Enter
def agregar_con_enter(event):
    agregar_estudiante()

# Crear ventana principal
ventana = tk.Tk()
ventana.title("Registro de Estudiantes")
ventana.geometry("650x450")
ventana.config(bg="#eaf2f8")

# Título visible
titulo = tk.Label(
    ventana,
    text="Aplicación GUI - Registro de Estudiantes",
    font=("Arial", 16, "bold"),
    bg="#eaf2f8"
)
titulo.pack(pady=10)

# Etiqueta
etiqueta = tk.Label(
    ventana,
    text="Ingrese el nombre del estudiante:",
    font=("Arial", 12),
    bg="#eaf2f8"
)
etiqueta.pack(pady=5)

# Campo de texto
entrada = tk.Entry(
    ventana,
    width=40,
    font=("Arial", 12)
)
entrada.pack(pady=5)

# Vincular la tecla Enter al campo de texto
entrada.bind("<Return>", agregar_con_enter)

# Frame para agrupar botones
frame_botones = tk.Frame(ventana, bg="#eaf2f8")
frame_botones.pack(pady=10)

# Botón Agregar
boton_agregar = tk.Button(
    frame_botones,
    text="Agregar estudiante",
    font=("Arial", 12),
    width=18,
    command=agregar_estudiante
)
boton_agregar.grid(row=0, column=0, padx=5)

# Botón Limpiar
boton_limpiar = tk.Button(
    frame_botones,
    text="Limpiar",
    font=("Arial", 12),
    width=18,
    command=limpiar_campo
)
boton_limpiar.grid(row=0, column=1, padx=5)

# Botón Eliminar
boton_eliminar = tk.Button(
    frame_botones,
    text="Eliminar estudiante",
    font=("Arial", 12),
    width=18,
    command=eliminar_estudiante
)
boton_eliminar.grid(row=0, column=2, padx=5)

# Lista de estudiantes
lista_estudiantes = tk.Listbox(
    ventana,
    width=50,
    height=12,
    font=("Arial", 11)
)
lista_estudiantes.pack(pady=10)

ventana.mainloop()