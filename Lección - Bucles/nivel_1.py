# Nivel 1 (Junior): for in, while
# Objetivo: Formas fundamentales para ejecutar bloques repetitivos.

print("--- While Básico (Bucle por Condición) ---")
# El while se ejecutará infinitamente MIENTRAS la condición sea Verdadera
contador = 0
while contador < 3:
    print(f"Procesando ciclo while nro: {contador}")
    # ¡Cuidado! Siempre asegúrate de tener una forma de romper la condición
    contador += 1 

print("\n--- For In (Bucle Iterable) ---")
# 'for' es extremadamente seguro. Recorre la lista de inicio a fin él mismo.
frutas = ["manzana", "peras", "uvas", "naranjas"]

# 'fruta' es una variable temporal local que se autodestruirá al terminar
for fruta in frutas: 
    print(f"Analizando elemento: {fruta.capitalize()}")
