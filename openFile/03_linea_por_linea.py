# 03_linea_por_linea.py
# Nivel 3: Manejando archivos más grandes
#
# .read() lee TODO el texto de un golpe. Si tu archivo pesa 4GB, tu PC se quedará sin RAM.
# La solución es tratar al archivo como una lista e iterar sobre él línea por línea.
# Así, Python sube a la memoria principal una sola línea a la vez.

print("--- Nivel 3: Línea por línea ---")

with open("ejemplo.txt", "r") as archivo:
    # enumerate nos permite llevar un contador fácilmente
    for numero_linea, linea in enumerate(archivo, start=1):
        # .strip() elimina los caracteres ocultos como los saltos de línea (\n) 
        # y los espacios al final para que no haya dobles saltos vacíos al imprimir.
        texto_limpio = linea.strip()
        print(f"Línea {numero_linea}: {texto_limpio}")
