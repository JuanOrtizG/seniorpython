# Nivel 1 (Junior): El Array Tradicional (La Lista de Python)
# Objetivo: Comprender las penalizaciones del Array Nativo `[]` de Python bajo el capó.

import time

# En Python, las Listas estándar son esencialmente Arrays Dinámicos por detrás.
array_masivo = list(range(1_000_000)) # Lista con un millón de elementos consecutivos.

print(f"Dimensiones del bloque de memoria: {len(array_masivo)} ítems\n")

# --- 1. Lectura O(1): Supersónica ---
# Acceder a una caja indexada específica no cuesta NADA de trabajo para el procesador.
inicio = time.time()
dato_extraido = array_masivo[800_000] # Vamos directo al 800mil
tiempo_lectura = time.time() - inicio
print(f"La Acceso al Index [800000] ({dato_extraido}) tardó: {tiempo_lectura:.6f} segundos.")

# --- 2. Inserción Indexada O(n): Lenta y Destructiva ---
# Si le pedimos a Python insertar un elemento extra en la posición "Índice Cero",
# Python tiene un trabajo titánico: Debe correr físicamente a tooooooodos el Millón de ítems 
# un paso de memoria hacia la derecha para hacerle hueco. ¡Un despropósito estructural!
inicio = time.time()
array_masivo.insert(0, "INTRUSO") 
tiempo_insercion = time.time() - inicio

print(f"La Inserción forzada inicial tardó: {tiempo_insercion:.6f} segundos.")
print("=> Nota como escribir al principio (Inserción en O(n)) es exponencialmente más lento que simplemente acceder.")

# A las Listas Enlazadas, esto que arriba fue lento, les toma Literalmente Cero tiempo. Allá vamos.
