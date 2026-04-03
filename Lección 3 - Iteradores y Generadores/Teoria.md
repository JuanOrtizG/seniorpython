# 📚 Módulo: Iteradores y Generadores

## Dominancia de la Memoria Abismal (Lazy Evaluation)
Si te pones a pensar como ingeniero de la NASA... ¿Alguna vez te preguntaste cómo carajos Python puede hacer un simple `for x in open("archivo_de_800_Gigabytes.csv"):` sin que tu pobre Computadora de apenas 8GB de RAM termine derretida instantáneamente por colapso de espacio? 

La respuesta milagrosa de los lenguajes modernos es la **Lazy Evaluation (Evaluación Perezosa)**. Un Iterador no carga ni arrastra UN MILLÓN de datos de golpe inyectándolos a tu RAM. Al contrario, retiene ciegamente únicamente a UN triste dato en sus manos, te lo da, y luego mira hacia adelante esperando buscar y darte el siguiente cuando tú se lo pidas. Gastando apenas 10 BYTES de memoria eternamente.

### Conceptos Clave
1. **Iterable (El Origen):** Todo objeto contenedor terrenal en el universo (Lista `[]`, Diccionario `{}`, String `"Hola"`) capaz de ser "recorrido".
2. **Iterador Puro (El Agente Operario):** Es una clase u Obrero físico instanciado que sabe cómo llevar en su cerebro un Contador Int invisible ("Registro de en qué maldita posición nos quedamos parados la última vez"). Utiliza los Dunders sagrados `__iter__()` y pide el que sigue con `__next__()`.
3. **Generadores (El Azúcar Sintáctico Absoluto `yield`):** Si resolviste la carpeta "generator" opcional sabrás esto. Los Generadores son la máxima evolución elegante, C-Optimizada de los viejos Iteradores manuales de OOP. Permiten a una función pausarse (Congelarse biológicamente) en medio del código usando 'yield', devolverte un valor de paso, y seguir viva ahí donde se quedó esperando tu llamado al siguiente respiro salvando tu procesamiento total.
