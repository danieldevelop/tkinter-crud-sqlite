from tkinter import *
from crud_listener import (inicializar_bd, salir_aplicacion, limpiar_campos, crear_usuario,
                           leer_usuario, actualizar_usuario, eliminar_usuario, aviso_licencia,
                           info_adicional)

def navbar_top(app, id_var, nombre_var, password_var, apellido_var, direccion_var, comentarios_widget):
    barra_menu = Menu(app)
    app.config(menu=barra_menu)

    bbdd_menu = Menu(barra_menu, tearoff=0)
    borrar_menu = Menu(barra_menu, tearoff=0)
    crud_menu = Menu(barra_menu, tearoff=0)
    ayuda_menu = Menu(barra_menu, tearoff=0)

    barra_menu.add_cascade(label="BBDD", menu=bbdd_menu)
    bbdd_menu.add_command(label="Conectar", command=inicializar_bd)
    bbdd_menu.add_command(label="Salir", command=lambda: salir_aplicacion(app))

    barra_menu.add_cascade(label="Borrar", menu=borrar_menu)
    borrar_menu.add_command(
        label="Borrar campos",
        command=lambda: limpiar_campos(id_var, nombre_var, password_var, apellido_var, direccion_var, comentarios_widget)
    )

    barra_menu.add_cascade(label="CRUD", menu=crud_menu)
    crud_menu.add_command(label="Crear", command=lambda: crear_usuario(nombre_var, password_var, apellido_var, direccion_var, comentarios_widget))
    crud_menu.add_command(label="Leer", command=lambda: leer_usuario(id_var, nombre_var, password_var, apellido_var, direccion_var, comentarios_widget))
    crud_menu.add_command(label="Actualizar", command=lambda: actualizar_usuario(id_var, nombre_var, password_var, apellido_var, direccion_var, comentarios_widget))
    crud_menu.add_command(label="Eliminar", command=lambda: eliminar_usuario(id_var, nombre_var, password_var, apellido_var, direccion_var, comentarios_widget))

    barra_menu.add_cascade(label="Ayuda", menu=ayuda_menu)
    ayuda_menu.add_command(label="Licencia", command=aviso_licencia)
    ayuda_menu.add_command(label="Acerca de", command=info_adicional)