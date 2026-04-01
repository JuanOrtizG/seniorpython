# 04_manejo_errores.py
# Nivel 4: Robustez, Errores y Codificación
#
# En el mundo real, los archivos pueden ser borrados o no tener permisos.
# Aquí atrapamos esos errores con try/except y agregamos 'encoding="utf-8"'.
# El encoding asegura que tildes, letras ñ e incluso emojis se lean bien.

print("--- Nivel 4: Manejo de Errores ---")

try:
    with open("ejemplo.txt", "r", encoding="utf-8") as archivo:
        contenido = archivo.read()
        print(contenido)
except FileNotFoundError:
    print("Error Crítico: El archivo 'ejemplo.txt' no existe. ¿Has asegurado de crearlo?")
except PermissionError:
    print("Error Crítico: Existe el archivo, pero no tienes permiso de tu sistema para leerlo.")
except Exception as e:
    # Atrapa cualquier otro error sorpresivo
    print(f"Ha ocurrido un error inesperado: {e}")
