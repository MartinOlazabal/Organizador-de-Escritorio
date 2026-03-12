# DesktopOrganizer

Script de Python que organiza automáticamente los archivos del escritorio moviéndolos a subcarpetas según su tipo.

## Carpetas que crea

| Carpeta | Extensiones |
|---|---|
| `Documentos` | `.doc` `.docx` `.pdf` `.txt` `.odt` `.rtf` `.ppt` `.pptx` |
| `HojasDeCalculo` | `.xls` `.xlsx` `.csv` `.ods` |
| `Imágenes` | `.jpg` `.jpeg` `.png` `.gif` `.bmp` `.svg` `.webp` `.tiff` `.ico` `.heic` `.raw` `.paint` `.psd` `.xcf` `.jfif` |
| `Videos` | `.mp4` `.mkv` `.avi` `.mov` `.wmv` `.flv` `.webm` |
| `Audio` | `.mp3` `.wav` `.flac` `.aac` `.ogg` `.wma` `.m4a` |
| `Ejecutables` | `.exe` `.msi` `.zip` `.rar` `.7z` `.tar` `.gz` |
| `Modelos3D` | `.stl` `.3mf` `.obj` `.step` `.stp` |
| `Scripts` | `.py` `.js` `.ts` `.html` `.css` `.json` `.xml` `.sh` `.bat` `.ps1` `.c` `.cpp` `.java` |

## Uso

```bash
python organizer.py
```

## Configuración

Edita la constante `ESCRITORIO` en `organizer.py` para apuntar a la carpeta que quieras organizar.  
Para agregar nuevos tipos de archivo, añade la extensión a la lista correspondiente en el diccionario `CATEGORIAS`.
