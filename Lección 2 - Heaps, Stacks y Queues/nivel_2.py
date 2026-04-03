# Nivel 2 (Junior): Queues - La Ineficiencia y el remedio de 'collections.deque'
# Objetivo: Comprender por qué una lista Python no sirve como Queue (Cola FIFO) y la forma correcta de instanciarla en el ecosistema Enterprise.

import time
from collections import deque

print("--- 1. El Mal Uso Teórico en Producción ---")
# ¿Recuerdas que append y pop al final son supersónicos O(1)?
# En una Cola el primero en llegar, primero en salir (FIFO). Es decir, sacas el CERO `pop(0)`.
# Al sacar el de la izquierda, todos los demás ítems se caen horriblemente a la izquierda perdiendo ciclos de CPU.

cola_mala = ["Cliente_A", "Cliente_B", "Cliente_C"]

print("La cola se formó:", cola_mala)
despachado = cola_mala.pop(0) # O(n)! Pesadillezco si hay un millón de clientes!
print(f"Fila lenta despachó a: {despachado}")


print("\n--- 2. La Arquitectura Enterprise: collections.deque ---")
# 'deque' (Double Ended Queue) no es un Array, internamente ¡Es una Lista Doblemente Enlazada construida en C Core!
# Permite insertar y borrar de la Izquierda o la Derecha de a 1, a coste de Tiempo y Matemática ¡CERO! O(1) Universal.

fila_servidor = deque()

# 1. Encolamiento por llegada natural
fila_servidor.append("Petición_Api_1")
fila_servidor.append("Petición_Api_2")
fila_servidor.append("Petición_Api_3")

print(f"Doble Cola formándose en el Server: {fila_servidor}")

# 2. Desencolamiento instantáneo al vuelo (El servidor triturando tareas de Cero y Uno)
print("=> La CPU engulle la tarea Nro 1 instantáneamente mediante 'popleft()':", fila_servidor.popleft())
print("=> Restantando sin afectarse colateralmente:", queue)
