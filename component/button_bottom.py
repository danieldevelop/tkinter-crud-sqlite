from tkinter import *
from crud_listener import crear_usuario, leer_usuario, actualizar_usuario, eliminar_usuario

def button_bottom(app, id_var, nombre_var, password_var, apellido_var, direccion_var, comentarios_widget):
    miFrame2 = Frame(app)
    miFrame2.pack()

    botonCrear = Button(miFrame2, text="Create", command=lambda: crear_usuario(nombre_var, password_var, apellido_var, direccion_var, comentarios_widget))
    botonCrear.grid(row=0, column=0, sticky=W, padx=10, pady=10)

    botonLeer = Button(miFrame2, text="Read", command=lambda: leer_usuario(id_var, nombre_var, password_var, apellido_var, direccion_var, comentarios_widget))
    botonLeer.grid(row=0, column=1, sticky=W, padx=10, pady=10)

    botonActualizar = Button(miFrame2, text="Update", command=lambda: actualizar_usuario(id_var, nombre_var, password_var, apellido_var, direccion_var, comentarios_widget))
    botonActualizar.grid(row=0, column=2, sticky=W, padx=10, pady=10)

    botonEliminar = Button(miFrame2, text="Delete", command=lambda: eliminar_usuario(id_var, nombre_var, password_var, apellido_var, direccion_var, comentarios_widget))
    botonEliminar.grid(row=0, column=3, sticky=W, padx=10, pady=10)
