# 📚 Módulo: Arrays y Listas Enlazadas (DSA)

## Comprendiendo la Memoria Secuencial
En Ciencias de la Computación, las "Estructuras de Datos" (Data Structures) dictan cómo organizamos y empaquetamos la información físicamente dentro del hardware de la RAM para que los algoritmos puedan procesarla de forma hiper-eficiente según el caso de uso.

En Python, la lista nativa o corchetes `[]` es en realidad un **Array Dinámico** programado por debajo en C, ¡No es una Lista Enlazada real!

### Arrays Lineales vs Listas Enlazadas (Linked Lists)
- **Arrays (Listas normales de Python):** Los elementos viven forzadamente hombro con hombro dentro de un bloque de memoria continuo y reservado. 
  - *Ventaja:* Acceder a un elemento por su índice numérico es supersónico `O(1)`.
  - *Desventaja:* Insertar/borrar elementos justo en el medio del Array es doloroso y costoso, porque fuerza a la computadora a empujar/arrastrar millones de datos colindantes un paso atrás o adelante  `O(n)`.
- **Listas Enlazadas (Linked Lists):** Cada elemento (nodo) vive desperdigado y perdido en cualquier parte inconexa de la inmensa RAM. Pero compensa porque cada nodo contiene un "Puntero" o GPS que indica la dirección exacta de donde está el siguiente nodo hermano. Formando así una cadena elástica.
  - *Ventaja:* Es rapidísimo e instantáneo insertar/borrar nodos en el medio de la nada `O(1)`. Simplemente "cortas" un cable GPS y lo reconectas apuntando a la nueva caja. Nada se empuja en la memoria.
  - *Desventaja:* Acceder al índice 500.000 es horriblemente lento `O(n)`. Porque, a diferencia de los Arrays que están todos juntos y mides el espacio físico para brincar, aquí debes caminar obligatoriamente desde la caja 1, abrirla para ver el GPS de la caja 2, ir a la caja 2, para ir a la 3... etc.

### Formato de esta Lección
Como Python no trae *Linked Lists* por defecto integradas, si un desarrollador Senior quiere sus formidables ventajas de inserción infinita y rápida, ¡Tiene que construir la clase desde cero! En los archivos del 1 al 5 lo haremos progresivamente.
