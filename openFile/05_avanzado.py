# 05_avanzado.py
# Nivel 5: Nivel Profesional
# 
# Utiliza `pathlib` en vez de cadenas (str) para evitar problemas entre Windows/Mac,
# pistas de tipo (Type Hints) para documentar y auto-completar en el editor, 
# y generadores (`yield`) para crear un flujo de datos modular.

from pathlib import Path
from typing import Generator

def leer_archivo_profesional(ruta: str | Path) -> Generator[str, None, None]:
    """
    Generador que emite las líneas no vacías de un archivo de texto.
    """
    ruta_archivo = Path(ruta)
    
    if not ruta_archivo.is_file():
         raise FileNotFoundError(f"Ruta inválida o archivo inexistente: {ruta_archivo.absolute()}")
         
    # pathlib tiene su propio método para abrir (.open)
    with ruta_archivo.open("r", encoding="utf-8") as archivo:
        for linea in archivo:
            # Enviar línea por línea y pausar la función hasta la siguiente iteración
            yield linea.strip()

if __name__ == "__main__":
    print("--- Nivel 5: Avanzado ---")
    mi_archivo = Path("ejemplo.txt")
    
    try:
        # Aquí es donde le pedimos al generador "dame la siguiente línea"
        for texto in leer_archivo_profesional(mi_archivo):
            # Solo imprimimos si la línea tiene texto (no está vacía)
            if texto: 
                print(f"-> {texto}")
    except Exception as error:
        print(f"No pudimos completar la lectura: {error}")
