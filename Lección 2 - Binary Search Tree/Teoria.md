# 📚 Módulo: Árboles de Búsqueda Binaria (Binary Search Tree)

## Divide y Vencerás (Logaritmos y Bases Militares)
Las listas enlazadas y arrays nos obligan a buscar datos de forma brutal y secuencial de esquina a esquina, lo que se conoce como complejidad de `O(n)` (Lineal). 
Si tienes una colección de mil millones de registros médicos de ciudadanos del mundo, y el que buscamos resulta ser justo el último, el pobre procesador de la computadora tiene que dar mil millones de pasos para darte la respuesta. Las Bases de Datos morirían bajo ese peso.

El **Árbol Binario de Búsqueda (BST)** soluciona esto estructurando la memoria en el espacio tridimensional de forma jerárquica, como las ramas de un inmenso árbol genealógico invertido.

### La Regla de Oro e Inquebrantable del BST
Comienzas siempre con un Nodo central y base clavado en tierra, al que llamamos `Raíz`.
A partir de ahí, la ramificación dicta que cada "Nodo" puede llegar a tener un máximo estricto de dos hijos debajo suyo (Izquierda y Derecha):
- Todo elemento o ID que sea **ESTRICTAMENTE MENOR** al valor de la Raíz, se va resbalando por los carriles a conectarse del **lado IZQUIERDO**.
- Todo elemento o ID que sea **ESTRICTAMENTE MAYOR**, se va filtrando hacia conectar de su **lado DERECHO**.

### El Efecto Mágico Matemático: O(log N)
Supongamos que el nodo central Raíz es el Número `50`. Tú le ordenas a la PC buscarte el registro con ID `190`.
La computadora lee `50`. Como tu `190` es claramente abismalmente más grande que el `50`, la computadora **IGNORA, DESECHA, Y CORTA MASIVAMENTE e instáneamente** absolutamente toda la mega-rama de la Izquierda. 
¡En literalmente 1 solo microsegundo de reloj, tu PC acaba de descartar efímeramente la mitad de los datos del Universo!

Para mil millones de datos salvajemente empaquetados, un *BST equilibrado o Balanceado* encuentra o descarta tu búsqueda no en mil millones de saltos, **sino en apenas ¡MÁXIMO 30 SALTOS VISUALES!**
A esto se lo venera en la programación con la letra de la perfección de Base Lógica Analítica: `O(log N)`. 
