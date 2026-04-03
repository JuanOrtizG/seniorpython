# Nivel 4 (Advanced): Thread-Safe Queues en Concurrencia Pura
# Objetivo: Utilizar el módulo especializado "queue" pensado 100% para compartir información 
# entre Múltiples Procesadores y Threads (Hilos) simultáneamente de manera hiper Segura (Thread-Safe Lock).

# Nota vital: 'deque' (Nivel 2) es estupendamente rápido y sirve para algoritmos en 1 solo núcleo CPU.
# Pero si levantas 5 Hilos concurrentes y los mandas a atacar y escribir a un deque al azar a la vez, se corrompe el RAM (Race Condition). 
# Para arquitectura en paralelo real, usarás SI O SI `import queue`.

import queue
import time

# Cola concurrente hiper-sellada con limite (Si entran 3 y metes un cuarto, explota, protegiendo al RAM contra Spam)
servidor_mensajeria = queue.Queue(maxsize=3)

print("--- Llenando Buffer del Servidor ---")
# 'put' encola bloqueando otros procesos concurrentes mientras entra
servidor_mensajeria.put("Mensaje_Alarma_1")
servidor_mensajeria.put("Mensaje_Alarma_2")
servidor_mensajeria.put("Mensaje_Alarma_3")

print(f"¿Servidor Saturado?: {servidor_mensajeria.full()}")

print("\n--- Operaciones de Seguridad (Timeouts) ---")
try:
    # Como la cola está a tope, Python "Congelará / Bloqueará este hilo" esperando pacientemente 
    # a que algún lector de otro hilo vacíe un huequito. 
    # Pero le inyectamos Timeout: Solo te esperaré 2 segundos.
    print("[+] Tratando de inyectar Mensaje 4 en cola congestionada...")
    servidor_mensajeria.put("Mensaje_Alarma_4_EXCEDENTE", timeout=2)
except queue.Full:
    print("[ERROR] Imposible inyectar. El Tiempo Expiró. Servidor de encolamiento saturado O(1).")
    
# A la par, el 'get()' vacío congelará a los lectores de hilos si se les acabaron los mensajes (El Buffer bajó a 0), 
# poniéndolos a "Dormir" ahorrando preciosos watts de energía al CPU mágicamente.
print(f"Extrayendo... {servidor_mensajeria.get()}")
