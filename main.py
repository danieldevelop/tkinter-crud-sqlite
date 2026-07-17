from tkinter import *
from modulo_tk import *
from component.navbar_top import navbar_top
from component.horizontal_form import horizontal_form
from component.button_bottom import button_bottom

root = Tk()
root.title("Practica Guida CRUD")
favicon(root, "favicon.ico")
centrar_ventana(root, 300, 430)
root.resizable(width=False, height=False)  # no permite redimensionar

# =======================================================================
# =======================================================================

# Variables del formulario, creadas UNA vez aquí
id_var = StringVar()
nombre_var = StringVar()
password_var = StringVar()
apellido_var = StringVar()
direccion_var = StringVar()

comentarios_widget = horizontal_form(root, id_var, nombre_var, password_var, apellido_var, direccion_var)

navbar_top(root, id_var, nombre_var, password_var, apellido_var, direccion_var, comentarios_widget)

button_bottom(root, id_var, nombre_var, password_var, apellido_var, direccion_var, comentarios_widget)

# =======================================================================
# =======================================================================

root.mainloop()
