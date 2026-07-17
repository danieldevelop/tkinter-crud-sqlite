from tkinter import *

def horizontal_form(app, id_var, nombre_var, password_var, apellido_var, direccion_var):
    miFrame = Frame(app)
    miFrame.pack()

    Label(miFrame, text="ID:").grid(row=0, column=0, padx=10, pady=10, sticky=W)
    Entry(miFrame, textvariable=id_var).grid(row=0, column=1, padx=10, pady=10)

    Label(miFrame, text="Nombre:").grid(row=1, column=0, padx=10, pady=10, sticky=W)
    cuadroNombre = Entry(miFrame, textvariable=nombre_var)
    cuadroNombre.grid(row=1, column=1, padx=10, pady=10)
    cuadroNombre.config(fg="red", justify="right")

    Label(miFrame, text="Password:").grid(row=2, column=0, padx=10, pady=10, sticky=W)
    cuadroPass = Entry(miFrame, textvariable=password_var)
    cuadroPass.grid(row=2, column=1, padx=10, pady=10)
    cuadroPass.config(show="*")

    Label(miFrame, text="Apellido:").grid(row=3, column=0, padx=10, pady=10, sticky=W)
    Entry(miFrame, textvariable=apellido_var).grid(row=3, column=1, padx=10, pady=10)

    Label(miFrame, text="Direccion:").grid(row=4, column=0, padx=10, pady=10, sticky=W)
    Entry(miFrame, textvariable=direccion_var).grid(row=4, column=1, padx=10, pady=10)

    Label(miFrame, text="Comentarios:").grid(row=5, column=0, padx=10, pady=10, sticky=W)

    frameComentarios = Frame(miFrame)
    frameComentarios.grid(row=5, column=1, padx=10, pady=10, sticky=W)

    textoComentarios = Text(frameComentarios, width=20, height=8)
    textoComentarios.pack(side=LEFT, fill=BOTH)

    scrollbar = Scrollbar(frameComentarios, command=textoComentarios.yview)
    scrollbar.pack(side=RIGHT, fill=Y)
    textoComentarios.config(yscrollcommand=scrollbar.set)

    return textoComentarios

