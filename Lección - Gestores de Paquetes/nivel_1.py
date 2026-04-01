# Nivel 1 (Junior): La Librería Estándar Nativa (Importando desde casa Segura)
# Objetivo: Identificar cómo se siente invocar una librería que ya vino regalada en el instalador `.exe` original de Python sin usar PIP.

# Existen enormes trozos de código súper potentes inyectados en la base 
# de tu computadora con C++ de los que no sabíamos su existencia.
import math
import os
import sys

print("--- 1. CÓDIGO NATIVO BUILT-IN ---")
# Estas 3 librerías monstruosas "No requirieron descargarse de internet hoy".
# Fueron cocinadas el día 1 que instalaste Python y se invocan con un Simple 'import'.

print("\n(Llamada a Math): Pi absoluto:")
print(">> ", math.pi)

print("\n(Llamada a OS): Directorio actual físico:")
print(">> ", os.getcwd())

print("\n(Llamada a Sys): Rutas base inyectadas de nuestro Instalador de Python raíz nativo:")
for path in sys.path[:3]:
    print(">> ", path)

# --- ¿Por qué necesitamos PIP externo entonces? ---
# ¡Porque la librería estándar de Python se quedó atrasada en el tiempo en Internet Ciber!
# Por ejemplo, si intentaras importar la superpotente y famosamente moderna librería 'Requests'
# (Que todo humano usaría para hacer cosas de Web Hacking y APIs Web Scrapping):
#
# import requests 
# 
# Python escupirá en tu cara: "ModuleNotFoundError: No module named 'requests'".
# Python jamás en su vida ha escuchado eso y no viene en su instalador. ¡Toca viajar a Internet con PIP!.
