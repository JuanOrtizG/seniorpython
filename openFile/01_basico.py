# 01_basico.py
# Nivel 1: La forma más rudimentaria (NO recomendada para producción)
# 
# Consiste en abrir el archivo, leer su contenido a una variable y luego CERRARLO manualmente.
# El problema principal es que si ocurre un error en la línea del '.read()',
# el programa se detiene y la línea '.close()' nunca se ejecuta, dejando el archivo abierto en memoria.

print("--- Nivel 1: Básico ---")

archivo = open("ejemplo.txt", "r")
contenido = archivo.read()
print(contenido)
archivo.close()
