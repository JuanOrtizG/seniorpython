# Resumen: Tipado Estático en Python

Este capítulo aborda la evolución para fortalecer proyectos en Python, pasando desde un lenguaje de tipado dinámico tradicional hacia un entorno más seguro, predecible y profesional mediante el uso de anotaciones de tipos estáticos.

## Conceptos Clave

*   **Duck Typing (Tipado Dinámico):** La filosofía clásica de Python ("Si camina como un pato y suena como un pato, es un pato"). El tipo de una variable está determinado en el transcurso de la ejecución (por su valor), no por una declaración previa. Aunque ofrece mucha flexibilidad, aumenta significativamente el riesgo de errores inesperados (bugs) en código de producción.

*   **Type Hints (Anotaciones de Tipo):** Es la sintaxis formal añadida a Python para indicar qué tipo de dato almacena una variable, qué parámetros requiere una función, y qué tipo de valor devuelve (ej. `def sumar(a: int, b: int) -> int:`). **No alteran la ejecución real del código**, pero documentan la intención estrictamente para los desarrolladores y las herramientas de chequeo.

*   **Colecciones Tipadas (`List`, `Dict`, `Tuple`):** En el contexto del tipado estático puro, usamos elementos del módulo nativo `typing` para ser estructurados no solo sobre el uso de listas/diccionarios, sino detallando **qué tipo de contenido exacto guardan en su interior** (ej. una lista que solo guarde strings es `List[str]`).

*   **Anotaciones Avanzadas:**
    *   **`Union` / `|`:** Permite que una variable o parámetro acepte múltiples opciones de tipos de datos de forma cerrada (ej. `Union[int, float]`).
    *   **`Optional`:** Es un atajo para declarar `Union[Tipo, None]`. Avisa explícitamente que una variable puede contener un tipo de valor o simplemente ser nula o venir vacía (`None`).
    *   **`Callable`:** Tipado especial que se utiliza cuando requieres asertar que un argumento es, en realidad, **otra función entera** pasándose por parámetro (conocidas como callbacks). En esta aserción debes declarar cuántos argumentos requiere y qué regresa la función.
    *   **`Any`:** Literalmente "cualquier tipo". Es un comodín que "apaga" las reglas de verificación. Le dice al linter "acepta lo que sea, no te fijes". Su uso debe ser evitado en proyectos robustos.

*   **Mypy (Linter del Tipado Estático):** Es una herramienta o programa de análisis estático. Se ejecuta desde la terminal para auditar el código fuente **ANTES de ejecutar el programa principal**. Mypy rastrea el código validando que todas las promesas hechas por tus Type Hints sean verdaderas. Si detecta incongruencias, lanza un error protector parando inspecciones de integración continua. El modo estricto (`mypy --strict`) es el más recomendado como estándar en la industria de alto nivel.
