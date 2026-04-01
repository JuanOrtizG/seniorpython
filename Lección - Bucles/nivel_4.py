# Nivel 4 (Advanced): List Comprehensions (Incrustaciones Listadas)
# Objetivo: Iterar listas y crear nuevas en formato matemática / 1-Línea sin penalizar el C-backend de forma pesada.

# Problema clásico en un IDE sin imaginación: "Quiero todos los números en esta lista al cuadrado y que solo pasen los pares"
numeros_crudos = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# --- Solución Lenta (Junior) ---
cuadrados_lentos = []
for n in numeros_crudos:
    if n % 2 == 0:
        cuadrados_lentos.append(n ** 2)

# --- Solución Rápida, Pythonic y Elegante (List Comprehension) ---
# Se lee como el español simple (de derecha a izquierda pero se ejecuta integrado): 
# [ ACCIÓN_A_GUARDAR (for X in Iteracion) (Opcional: Solo si ESTO es Verdad) ]
cuadrados_exprs = [n ** 2 for n in numeros_crudos if n % 2 == 0]

print(f"Muestra inicial depositada: {numeros_crudos}")
print(f"Rendimiento Comprehension: {cuadrados_exprs}")

# También puedes formatear Dataframes de golpe:
nombres = ["juan", "pedro", "maria"]
nombres_mayus = [nombre.capitalize() for nombre in nombres]
print(f"Formateado en masa: {nombres_mayus}")
