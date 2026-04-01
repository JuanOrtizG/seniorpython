# 📚 Módulo: Recursividad

## El Espejo Infinito
La recursividad es un fenómeno arquitectónico que ocurre cuando una función **se llama a sí misma desde adentro de su propio bloque de código**.
Puede ser sumamente antinatural y difícil de visualizar mentalmente la primera vez, pero es en absoluto, la única manera sana y lógica de resolver y transitar por "Estructuras de Datos No-Lineales", como el inmenso ramaje de los Árboles Binarios del módulo anterior o los Grafos complejos.

### Las Dos Reglas de Tránsito Inquebrantables
Si una función se llama a sí misma por los siglos de los siglos, tu PC tiene un colapso inminente. Por eso todo algoritmo recursivo debe cumplir lo siguiente:

1. **El Caso Base (El Freno de Emergencia Absoluto):** Lo **PRIMERÍSIMO** que debe tener la función al abrirse, es una condición `if` extrema que dicte ¡CUÁNDO DEBE PARAR DE LLAMARSE!. Si lo olvidas, la función entrará en un túnel sin salida reventando hasta las cenizas el `Call Stack` (La Pila LIFO) de tu memoria RAM.
2. **La Llamada Recursiva (El Paso de Fe Modificado):** La función se llama a sí misma al final del código, *pero inyectándole a los de abajo parámetros numéricamente modificados* que fuercen sí o sí a acercarse, en cada ciclo e iteración, cada vez más de cara contra la pared del Freno de Emergencia (Caso Base).

### En esta Lección...
Aprenderás desde hacer conteos básicos (Nivel 1), repasar la matemática legendaria factorial (Nivel 2) y Fibonacci (Nivel 3). Veremos cómo curar el enorme problema de rendimiento mortal de Fibonacci en el Nivel 4 usando la sagrada "Cache de Memoria Temporal", y finalmente un simulador hacker en el Nivel 5 para escanear carpetas reales en tu PC usando Inmersión Recursiva.
