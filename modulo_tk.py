import os
import urllib.request

def centrar_ventana(ventana, ancho, alto):
    """
    Centra cualquier ventana de tkinter en la pantalla.

    Parámetros:
    ventana -- La instancia de la ventana (Tk o Toplevel)
    ancho   -- Ancho deseado para la ventana
    alto    -- Alto deseado para la ventana
    """
    # Obtenemos el ancho y alto de la pantalla
    ancho_pantalla = ventana.winfo_screenwidth()
    alto_pantalla = ventana.winfo_screenheight()

    # Calculamos la posición X y Y para centrar
    x = (ancho_pantalla // 2) - (ancho // 2)
    y = (alto_pantalla // 2) - (alto // 2)

    # Asignamos la geometría con la posición calculada
    ventana.geometry(f"{ancho}x{alto}+{x}+{y}")


def favicon(ventana, url_local):
    """
    Intenta cargar el favicon local. Si no existe, lo descarga desde internet.

    Parámetros:
    ventana       -- La ventana de tkinter (Tk o Toplevel)
    url_local     -- Ruta del archivo .ico local (ej: "favicon.ico")
    """
    url_internet = "https://www.python.org/favicon.ico"  # URL fija de respaldo

    if os.path.exists(url_local):
        # Si el archivo ya existe localmente, lo usamos directamente
        ventana.iconbitmap(url_local)
    else:
        try:
            # Descargamos el ícono desde internet y lo guardamos localmente
            urllib.request.urlretrieve(url_internet, url_local)
            ventana.iconbitmap(url_local)
        except Exception as e:
            print(f"No se pudo descargar el ícono: {e}")