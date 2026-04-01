# 02_con_with.py
# Nivel 2: Utilizando el "Context Manager" (La forma estándar y recomendada)
#
# La palabra clave 'with' se encarga de llamar a '.close()' de manera automática
# una vez que se termina el bloque de código indentado (incluso si ocurre un error a la mitad).
# Es más limpio y previene fugas de memoria.

print("--- Nivel 2: Uso de 'with' ---")

with open("ejemplo.txt", "r") as archivo:
    contenido = archivo.read()
    print(contenido)
