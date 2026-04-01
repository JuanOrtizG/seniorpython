# 📚 Módulo: Heaps, Stacks y Queues (Pilas y Colas)

## LIFO vs FIFO y la Gestión de Prioridades
En el procesamiento de datos masivos y la arquitectura de mensajería asíncrona (como RabbitMQ, Celery, o Celery Redis), el orden en el que despachamos la información es sagrado. No todos los clientes o tareas deben tratarse por igual.

### Los Tres Reyes Estructurales
1. **Stack (Pila):** 
   - **Arquitectura:** **LIFO** (Last In, First Out). El último registro que entra, es forzosa y obligatoriamente el primero en salir.
   - **Metáfora:** Apilar platos sucios en un restaurante. El último que pusiste arriba es el primero que lavas. 
   - **Uso en Backend:** Historial "Atrás" de los navegadores, Función Deshacer (Ctrl+Z) y la "Pila de Llamadas" de funciones de tu propio procesador CPython (Call Stack).
   
2. **Queue (Cola):** 
   - **Arquitectura:** **FIFO** (First In, First Out). El primero en llegar es el primero en ser atendido. ¡Justicia absoluta!
   - **Metáfora:** La fila del supermercado civilizada.
   - **Uso en Backend:** Servidores web y APIs resolviendo requests de clientes de Amazon en orden de llegada, Buffers de video/streaming.

3. **Heap (Cola de Prioridad o Montículo):** 
   - **Arquitectura:** No importa cuándo llegaste, importa **quién tiene el nivel de urgencia más alto**. El Heap Tree siempre te devolverá matemáticamente el número más bajo (Min-Heap) o el más alto (Max-Heap) en velocidad extrema `O(1)`.
   - **Metáfora:** La sala de urgencias de un Hospital. Llegaste primero por una tos, pero si entra alguien con un infarto de último, la fila se ignora y el de infarto entra primero.
   - **Uso en Backend:** Balanceadores de Tareas (urgencias médicas), Algoritmos de caminos (El GPS buscando la ruta más corta con Dijkstra).
