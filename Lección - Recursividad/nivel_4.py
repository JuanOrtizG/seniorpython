# Nivel 4 (Advanced): Evitando la Explosión Binaria mediante Memoization (Diccionarios + Decoradores)
# Objetivo: Reducir un algoritmo caótico O(2^n) que quemaría PCs a una genialidad Relámpago O(n) resuelta en microsegundos usando la Memoria Oculta.

import time
from functools import lru_cache

# RETO ENTERPRISE: La computadora calculaba el Puesto [8] 500.000 veces en diferentes ramas porque el pobre Clon inferior no sabía 
# que su Clon hermano de otra rama infinita ya había calculado ese molesto Puesto[8] hace 5 horas.
# SOLUCIÓN: Usar un cuaderno anotador (Diccionario Caché). Si alguien te pide el 8, primero miras el cuaderno. 
# Si ya está anotado ahí, ¡NO LO CALCULAS NI INVOCAS FUNCIÓN!, Simplemente das la respuesta desde el cuaderno. Al instante.

# El Built-in decorador `@lru_cache` de Python HACE EXACTAMENTE ESTA MAGIA DE GUARDAR EN MEMORIA (Memoizar) LOS RETORNOS CÓMPLEX automaticamente!
@lru_cache(maxsize=None)
def fib_memoria_suprema(n: int) -> int:
    if n < 2: 
        return n
    # Ya no explotamos, el 'decorador' arriba envuelve y vigila esta división:
    return fib_memoria_suprema(n - 1) + fib_memoria_suprema(n - 2)

print("--- Benchmark Límite ---")
inicio = time.time()

# ¡Pedimos calcular el Número 100 de Fibonacci!
# Sin el decorador de arriba, esto te fundiría el CPU entero y tendrías que reiniciar tu computadora 
# después de 5 horas a la espera de sus quintillones de llamadas simultáneas.
resultado_titanico = fib_memoria_suprema(150) 
tiempo = time.time() - inicio

print(f"La masa monstruosa Fibonacci del índice [150] asombra ser: \n{resultado_titanico}")
print(f"\n=> Tiempo de Computación Salvado: {tiempo:.8f} milisegundos gracias al Caché Memorizado Arquitectónico!")
