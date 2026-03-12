import os
import shutil

# ---------------------------------------------------------------------------
# Ruta del escritorio a organizar.
# Cambia este valor si quieres apuntar a otra carpeta.
# ---------------------------------------------------------------------------
ESCRITORIO = r"C:\Users\Hugo\Desktop"

# ---------------------------------------------------------------------------
# Mapa de extensiones → nombre de carpeta destino.
# Para agregar un nuevo tipo, solo añade su extensión a la lista correcta
# o crea una entrada nueva con el nombre de carpeta que prefieras.
# ---------------------------------------------------------------------------
CATEGORIAS: dict[str, list[str]] = {
    "Documentos": [
        "doc", "docx", "pdf", "txt", "odt", "rtf", "ppt", "pptx",
    ],
    "HojasDeCalculo": [
        "xls", "xlsx", "csv", "ods",
    ],
    "Imágenes": [
        "jpg", "jpeg", "jfif", "png", "gif", "bmp", "svg",
        "webp", "tiff", "ico", "heic", "raw", "paint", "psd", "xcf",
    ],
    "Videos": [
        "mp4", "mkv", "avi", "mov", "wmv", "flv", "webm",
    ],
    "Audio": [
        "mp3", "wav", "flac", "aac", "ogg", "wma", "m4a",
    ],
    "Ejecutables": [
        "exe", "msi", "zip", "rar", "7z", "tar", "gz",
    ],
    "Modelos3D": [
        "stl", "3mf", "obj", "step", "stp",
    ],
    "Scripts": [
        "py", "js", "ts", "html", "css", "json", "xml",
        "sh", "bat", "ps1", "c", "cpp", "java",
    ],
}

# ---------------------------------------------------------------------------
# Construye un diccionario invertido  extensión → carpeta  para búsquedas O(1).
# Ejemplo: {"pdf": "Documentos", "jpg": "Imágenes", ...}
# ---------------------------------------------------------------------------
EXTENSION_A_CARPETA: dict[str, str] = {
    ext: carpeta
    for carpeta, extensiones in CATEGORIAS.items()
    for ext in extensiones
}


def crear_carpetas(escritorio: str) -> dict[str, str]:
    """
    Crea las carpetas destino dentro del escritorio si aún no existen.
    Devuelve un diccionario  nombre → ruta absoluta  listo para usar.
    """
    rutas: dict[str, str] = {}
    for nombre in CATEGORIAS:
        ruta = os.path.join(escritorio, nombre)
        os.makedirs(ruta, exist_ok=True)   # exist_ok evita el chequeo manual
        rutas[nombre] = ruta
    return rutas


def obtener_extension(nombre_archivo: str) -> str:
    """
    Extrae la extensión de un archivo y la devuelve en minúsculas.
    Si el archivo no tiene extensión devuelve una cadena vacía.
    """
    _, ext = os.path.splitext(
        nombre_archivo)   # forma más robusta que split('.')
    return ext.lstrip(".").lower()


def organizar_escritorio(escritorio: str = ESCRITORIO) -> None:
    """
    Recorre todos los archivos del escritorio y los mueve a la subcarpeta
    correspondiente según su extensión.

    Parámetros
    ----------
    escritorio : str
        Ruta de la carpeta a organizar. Por defecto usa la constante ESCRITORIO.
    """
    # Crea (o verifica) todas las carpetas destino de una sola vez
    carpetas = crear_carpetas(escritorio)

    # Contadores para el resumen final
    movidos = 0
    omitidos = 0
    errores = 0

    # Itera sobre cada elemento del escritorio
    for nombre in os.listdir(escritorio):
        ruta = os.path.join(escritorio, nombre)

        # Ignora subcarpetas; solo procesa archivos sueltos
        if not os.path.isfile(ruta):
            continue

        ext = obtener_extension(nombre)

        # Busca la carpeta destino en el mapa invertido (O(1))
        carpeta_destino = EXTENSION_A_CARPETA.get(ext)

        if carpeta_destino is None:
            # Extensión no reconocida: informa y continúa
            print(f"[OMITIDO]  Tipo desconocido '.{ext}' → {nombre}")
            omitidos += 1
            continue

        destino = carpetas[carpeta_destino]

        try:
            shutil.move(ruta, destino)
            print(f"[OK]  '{nombre}'  →  {carpeta_destino}/")
            movidos += 1
        except Exception as e:
            print(f"[ERROR]  No se pudo mover '{nombre}': {e}")
            errores += 1

    # Resumen de la ejecución
    print(f"\n--- Resumen ---")
    print(f"  Movidos : {movidos}")
    print(f"  Omitidos: {omitidos}  (extensión no reconocida)")
    print(f"  Errores : {errores}")


# Punto de entrada: se ejecuta solo cuando corres este archivo directamente.
if __name__ == "__main__":
    organizar_escritorio()
