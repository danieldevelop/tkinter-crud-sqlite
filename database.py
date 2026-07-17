import sqlite3 as sql
from datetime import datetime
from typing import Any


NOMBRE_BD = "Usuario.db"


def conectar():
    conexion = sql.connect(NOMBRE_BD)
    conexion.row_factory = sql.Row  # para acceder por nombre de columna
    return conexion


def desconectar(conexion):
    conexion.close()


def crear_tabla():
    """Crea la tabla 'usuario' si no existe todavía."""
    conexion = conectar()
    cursor = conexion.cursor()

    # Verificamos si la tabla ya existe ANTES de crearla
    cursor.execute("""
                   select name from sqlite_master 
                   where type='table' and name='datos_usuario'
                   """)
    existe = cursor.fetchone()

    if not existe:
        cursor.execute("""
                       create table if not exists datos_usuario
                       (
                           id_usuario     integer primary key autoincrement,
                           nombre_usuario varchar(45)  not null,
                           password       varchar(255) not null,
                           apellido       varchar(45)  not null,
                           direccion      varchar(45),
                           comentarios    varchar(255),
                           created_at     datetime,
                           updated_at     datetime,
                           deleted_at     datetime
                       )
                       """)
        conexion.commit()

    desconectar(conexion)
    return existe  # True si ya existía, False si se acaba de crear


def insertar(tabla, datos):
    """
    datos: diccionario {columna: valor}, ej: {"codigo_producto": "AR01", "nombre_producto": "pelota"}
    """
    conexion = conectar()
    cursor = conexion.cursor()

    datos = datos.copy()
    datos["created_at"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    columnas = ", ".join(datos.keys())
    signos = ", ".join(["?"] * len(datos))
    consulta = f"insert into {tabla} ({columnas}) values ({signos})"

    cursor.execute(consulta, tuple(datos.values()))
    conexion.commit()
    desconectar(conexion)


def seleccionar(tabla: object, campos: object = None, condicion: object = None, valores: object = None) -> list[Any]:
    """
    tabla: nombre de la tabla
    campos: lista de columnas a mostrar, ej: ["nombre_producto", "precio"]. None = todas (*)
    condicion: string tipo "codigo_producto = ?"
    valores: tupla con los valores para la condicion, ej: ("AR01",)
    """
    conexion = conectar()
    cursor = conexion.cursor()

    columnas = ", ".join(campos) if campos else "*"
    consulta = f"select {columnas} from {tabla} where deleted_at is null"

    if condicion:
        consulta += f" and {condicion}"

    cursor.execute(consulta, valores or ())
    resultado = cursor.fetchall()
    desconectar(conexion)
    return resultado


def actualizar(tabla, datos, condicion, valores_condicion):
    """
    datos: diccionario {columna: valor} a actualizar
    condicion: string tipo "codigo_producto = ?"
    valores_condicion: tupla con los valores para la condicion
    """
    conexion = conectar()
    cursor = conexion.cursor()

    datos = datos.copy()
    datos["updated_at"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    set_clausula = ", ".join([f"{campo} = ?" for campo in datos.keys()])
    consulta = f"update {tabla} set {set_clausula} where {condicion}"

    cursor.execute(consulta, tuple(datos.values()) + valores_condicion)
    conexion.commit()
    desconectar(conexion)


def eliminar(tabla, condicion, valores_condicion):
    """
    Soft delete: en vez de borrar, actualiza deleted_at con la fecha/hora actual.
    condicion: string tipo "codigo_producto = ?"
    valores_condicion: tupla con los valores para la condicion
    """
    conexion = conectar()
    cursor = conexion.cursor()

    fecha_actual = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    consulta = f"update {tabla} set deleted_at = ? where {condicion}"

    cursor.execute(consulta, (fecha_actual,) + valores_condicion)
    conexion.commit()
    desconectar(conexion)