# 📚 Módulo: Algoritmos de Ordenamiento (Sorting Algorithms)

## Ordenando el Caos Numérico 101
En un día laboral con Python tú simplemente le darías pereza a tu cerebro logarítmico y llamarías a `.sort()` u `sorted()`. Todo funciona a la perfección.
Sin embargo, esas directivas ocultan mágicamente **Timsort** (un mega-algoritmo infernal escrito en 2002 especialmente para Python, mezcla mutante de MergeSort con InsertionSort optimizado en memoria C). 
Y, a pesar de esto estar solucionado desde el siglo pasado para tí, en entrevistas de empresas Top-Tier (FANG / MAANG) y en estructuras de Data Science base, el entender por qué algunos ordenamientos crashean y otros son celestiales, es la diferencia estructural de la oferta económica.

### Las Familias de Intercalado
1. **Los Torpes y Básicos (O(n²)):** Bubble Sort (El famoso Burbujeo), Insertion Sort, Selection Sort. Sirven para listas virtualmente enanas de pocas cartas. Como usan Doble Bucles `for x in for y`, gastan la RAM y CPU espantosamente en cuadrática exponencial. Equivalen al cerebro de un niño acomodando cromos manualmente.
2. **Los Profesionales Asesinos (O(n log n)):** Merge Sort, Quick Sort y Timsort. Entienden la inmensidad. Utilizan el legendario y antiquísimo principio del Sun Tzu implementado en RAM: *"Divide y Vencerás"*. Pican y fragmentan la lista en dos mitades infinita y ciegamente hacia abajo (usando nuestro queridísimo módulo `Recursión`), las arreglan en microtamaños invencibles en nanosegundos y las vuelven a unir cosidas hasta el tope mayor. Destrozan barreras binarias.
