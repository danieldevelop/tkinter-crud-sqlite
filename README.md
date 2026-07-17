# Práctica Guiada CRUD - Tkinter + SQLite

Aplicación de escritorio desarrollada en Python con Tkinter, que implementa un CRUD (Create, Read, Update, Delete) completo sobre una base de datos SQLite, como práctica personal siguiendo el curso de Píldoras Informáticas.

![Python](https://img.shields.io/badge/Python-3.11-blue)
![Tkinter](https://img.shields.io/badge/GUI-Tkinter-orange)
![SQLite](https://img.shields.io/badge/Database-SQLite-lightgrey)

## 📋 Descripción

Formulario de gestión de usuarios con interfaz gráfica, que permite crear, consultar, actualizar y eliminar registros, aplicando buenas prácticas como:

- Separación de responsabilidades (interfaz, lógica de negocio y acceso a datos en archivos distintos).
- **Soft delete**: los registros no se eliminan físicamente, se marcan con fecha de eliminación (`deleted_at`).
- Encriptación de contraseñas con hash MD5 antes de almacenarlas.
- Validación de campos obligatorios antes de guardar.
- Manejo de errores con `try/except` y mensajes claros al usuario.
- Soporte de entrada por mouse y teclado.

## 🗂️ Estructura del proyecto

```
practicaguiada/
│
├── main.py                    # Punto de entrada de la aplicación
├── database.py                 # Conexión y operaciones CRUD sobre SQLite
├── crud_listener.py            # Lógica que conecta la interfaz con la base de datos
├── modulo_tk.py                 # Utilidades reutilizables de Tkinter (centrar ventana, favicon)
├── favicon.ico                  # Ícono de la aplicación
│
├── component/
│   ├── navbar_top.py            # Barra de menú superior (BBDD, Borrar, CRUD, Ayuda)
│   ├── horizontal_form.py       # Formulario con los campos de usuario
│   └── button_bottom.py         # Botones de acción (Create, Read, Update, Delete)
│
└── Usuario.db                   # Base de datos SQLite (se genera automáticamente)
```

## ⚙️ Funcionalidades

### Menú superior
- **BBDD → Conectar**: crea la tabla `datos_usuario` si no existe, y notifica si ya estaba creada.
- **BBDD → Salir**: cierra la aplicación con confirmación previa.
- **Borrar → Borrar campos**: limpia todos los campos del formulario.
- **CRUD**: accesos directos a las mismas operaciones de los botones inferiores.

### Botones de acción
| Botón | Función |
|---|---|
| **Create** | Inserta un nuevo usuario, validando que nombre, password y apellido no estén vacíos |
| **Read** | Busca un usuario por ID y muestra sus datos en el formulario |
| **Update** | Actualiza los datos del usuario según el ID ingresado |
| **Delete** | Realiza un soft delete del usuario (marca `deleted_at`, no borra el registro) |

## 🗃️ Estructura de la base de datos

```sql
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
```

Los campos `created_at`, `updated_at` y `deleted_at` se gestionan automáticamente:
- `created_at` se rellena al insertar un registro.
- `updated_at` se rellena cada vez que se actualiza un registro.
- `deleted_at` se rellena al "eliminar" (soft delete), y las consultas de lectura ignoran los registros con este campo relleno.

## 🚀 Cómo ejecutar

1. Clonar el repositorio:
   ```bash
   git clone https://github.com/tu-usuario/practicaguiada.git
   cd practicaguiada
   ```

2. Ejecutar la aplicación (no requiere librerías externas, Tkinter y SQLite vienen incluidos con Python):
   ```bash
   python main.py
   ```

3. Al abrir la aplicación, ir a **BBDD → Conectar** para crear la tabla la primera vez.

## 🔧 Requisitos

- Python 3.10 o superior (por el uso de `match`/`case` en la lógica de operaciones).

## 📦 Generar ejecutable (Windows)

Si prefieres no correr el proyecto con Python instalado, puedes generar un `.exe` con [PyInstaller](https://pyinstaller.org/):

```bash
pip install pyinstaller
pyinstaller --onefile --windowed --icon=favicon.ico --name=GestionUsuarios main.py
```

El ejecutable se genera en la carpeta `dist/GestionUsuarios.exe`. La primera vez que lo abras, ve a **BBDD → Conectar** para crear la base de datos.

## 🏷️ Versiones

Consulta la sección de [Releases](../../releases) para ver el historial de versiones publicadas.

## 📌 Notas de aprendizaje

Este proyecto fue desarrollado como práctica personal para reforzar conceptos de:
- Programación orientada a eventos con Tkinter.
- Modularización de código en Python (separación por archivos y responsabilidades).
- Uso de `StringVar` para conectar variables con widgets.
- Consultas parametrizadas en SQLite para evitar SQL Injection.
- Patrón de "soft delete" en bases de datos.

## 📄 Licencia

Este proyecto es de uso libre con fines educativos.