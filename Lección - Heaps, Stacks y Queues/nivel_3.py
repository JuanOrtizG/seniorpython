# Nivel 3 (Semiconsiderado): Módulo `heapq` para Min-Heaps Nativos
# Objetivo: Ordenar prioridades numéricas orgánicamente sin usar .sort() pesados `O(n log n)`.

import heapq

# Imagina que estos son tiempos vitales en milisegundos que les restan a unas tareas del OS en explotar.
# Están totalmente desordenados.
tiempos_cpu_restantes = [85, 10, 5, 200, 1]

print(f"Base Original SUCIA: {tiempos_cpu_restantes}")

# MAGIA #1: Heapify  ->  O(n)
# Convierte nuestra lista plana y normal, en un "Árbol Binario de tipo HEAP" in situ en memoria.
# La regla base del Min-Heap es estricta: El hijo no puede ser menor que el padre. El más bajo asciende a los Cielos [0].
heapq.heapify(tiempos_cpu_restantes)

print(f"Estructura Heapeada Mantenida Místicamente: {tiempos_cpu_restantes}")
print(f"Coronado como el más bajo automáticamente en posición [0]: {tiempos_cpu_restantes[0]}")

print("\n--- Inserción y Extracción Segregada Dinámica ---")
# No puedes usar append(). Romperías el árbol. Usas las funciones del módulo heapq:

# Insertamos un 2. Matemáticamente flotará y subirá empujando por el entramado hasta llegar casi a la cima
heapq.heappush(tiempos_cpu_restantes, 2)
print("Se infiltró un [2]. El Heap se ordenó internamente solo.")

# Pop: Extrae siempre desde la cima [0] y el árbol sube a los de abajo al vuelo para coronar un nuevo rey.
urgencia_top = heapq.heappop(tiempos_cpu_restantes)
print(f"Servidor extrajo lo más urgente: {urgencia_top} ms | (Los datos remanentes son: {tiempos_cpu_restantes})")
