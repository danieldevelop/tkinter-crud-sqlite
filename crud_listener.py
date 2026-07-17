from database import crear_tabla, insertar, seleccionar, actualizar, eliminar
from tkinter import messagebox, END
import hashlib
import sqlite3

def inicializar_bd():
    ya_existia = crear_tabla()
    if ya_existia:
        messagebox.showwarning("Base de datos", "La tabla ya estaba creada")
    else:
        messagebox.showinfo("Base de datos", "Tabla creada correctamente")


def salir_aplicacion(app):
    # valor = messagebox.askquestion("InterfaceGUI", "¿Desea salir de la aplicacion?")
    valor = messagebox.askokcancel("InterfaceGUI", "¿Desea salir de la aplicacion?")

    # if valor == "yes":
    if valor:
        app.destroy()


def limpiar_campos(id_var, nombre_var, password_var, apellido_var, direccion_var, comentarios_widget):
    id_var.set("")
    nombre_var.set("")
    password_var.set("")
    apellido_var.set("")
    direccion_var.set("")
    comentarios_widget.delete("1.0", END)


def encriptar_password(password):
    return hashlib.md5(password.encode()).hexdigest()


def crear_usuario(nombre_var, password_var, apellido_var, direccion_var, comentarios_widget):
    nombre = nombre_var.get().strip()
    password = password_var.get().strip()
    apellido = apellido_var.get().strip()

    if not nombre or not password or not apellido:
        messagebox.showwarning("Practica Guiada CRUD", "Nombre, password y apellido son obligatorios")
        return  # detiene la función aquí, no sigue al insertar

    try:
        insertar("datos_usuario", {
            "nombre_usuario": nombre,
            "password": encriptar_password(password),
            "apellido": apellido,
            "direccion": direccion_var.get(),
            "comentarios": comentarios_widget.get("1.0", END).strip()
        })
        messagebox.showinfo("Practica Guiada CRUD", "Usuario guardado correctamente")

    except sqlite3.IntegrityError:
        messagebox.showerror("Practica Guiada CRUD", "Faltan campos obligatorios (nombre, password o apellido)")

    except Exception as e:
        messagebox.showerror("Practica Guiada CRUD", f"Ocurrió un error inesperado: {e}")


def leer_usuario(id_var, nombre_var, password_var, apellido_var, direccion_var, comentarios_widget):
    try:
        resultado = seleccionar("datos_usuario", condicion="id_usuario = ?", valores=(id_var.get(),))

        if resultado:
            usuario = resultado[0]  # fetchall() devuelve una lista, tomamos el primer (y único) resultado
            nombre_var.set(usuario["nombre_usuario"])
            password_var.set(usuario["password"])
            apellido_var.set(usuario["apellido"])
            direccion_var.set(usuario["direccion"])

            comentarios_widget.delete("1.0", END)
            comentarios_widget.insert("1.0", usuario["comentarios"])
        else:
            messagebox.showwarning("Practica Guiada CRUD", "No se encontró ningún usuario con ese ID")

    except Exception as e:
        messagebox.showerror("Practica Guiada CRUD", f"Ocurrió un error inesperado: {e}")


def actualizar_usuario(id_var, nombre_var, password_var, apellido_var, direccion_var, comentarios_widget):
    nombre = nombre_var.get().strip()
    password = password_var.get().strip()
    apellido = apellido_var.get().strip()

    if not nombre or not password or not apellido:
        messagebox.showwarning("Practica Guiada CRUD", "Nombre, password y apellido son obligatorios")
        return  # detiene la función aquí, no sigue al insertar

    try:
        actualizar("datos_usuario", {
            "nombre_usuario": nombre,
            "password": encriptar_password(password),
            "apellido": apellido,
            "direccion": direccion_var.get(),
            "comentarios": comentarios_widget.get("1.0", END).strip()
        }, "id_usuario = ?", (id_var.get(),))  # <- corregido: paréntesis alrededor
        messagebox.showinfo("Practica Guiada CRUD", "Usuario actualizado correctamente")

    except sqlite3.IntegrityError:
        messagebox.showerror("Practica Guiada CRUD", "Faltan campos obligatorios (nombre, password o apellido)")

    except Exception as e:
        messagebox.showerror("Practica Guiada CRUD", f"Ocurrió un error inesperado: {e}")


def eliminar_usuario(id_var, nombre_var, password_var, apellido_var, direccion_var, comentarios_widget):
    if not id_var.get().strip():
        messagebox.showwarning("Practica Guiada CRUD", "Debe ingresar un ID para eliminar")
        return

    valor = messagebox.askokcancel("Practica Guiada CRUD", "¿Desea eliminar este usuario?")
    if not valor:
        return

    try:
        eliminar("datos_usuario", "id_usuario = ?", (id_var.get(),))
        messagebox.showinfo("Practica Guiada CRUD", "Usuario eliminado correctamente")
        limpiar_campos(id_var, nombre_var, password_var, apellido_var, direccion_var, comentarios_widget)

    except Exception as e:
        messagebox.showerror("Practica Guiada CRUD", f"Ocurrió un error inesperado: {e}")


def aviso_licencia():
    messagebox.showinfo("Practica Guiada CRUD", "Producto bajo licencia GNU")


def info_adicional():
    messagebox.showinfo("Practica Guiada CRUD", "Copyright © 2025-2026 Practica Guiada CRUD")