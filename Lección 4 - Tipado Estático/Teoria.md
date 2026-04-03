# 📚 Módulo: Tipado Estático Moderno (Type Hints y Mypy)

## El Tipado Dinámico y el Duck Typing
Por diseño, Python es un lenguaje de **tipado dinámico**, muy conocido por aplicar el concepto de *Duck Typing*: "Si camina como un pato y grazna como un pato, entonces es un pato". Esto significa que la validez del uso de un objeto se define por los métodos y atributos que posee en lugar de su tipo o clase subyacente.

En Python, las variables no están atadas a un tipo de dato específico de forma estricta. Es posible asignar `edad = 25` (un número entero) y más adelante en el mismo flujo reasignar `edad = "Veinte"` (una cadena de texto) sin que el intérprete te detenga durante la escritura. Sin embargo, en bases de código extensas, esto se vuelve propenso a errores; si posteriormente intentas operar con esta variable en un contexto numérico (por ejemplo: `edad + 5`), la aplicación fallará causando un error en tiempo de ejecución (Runtime Error).

Lenguajes orientados decididamente al tipado estático fuerte (como Java, C# o Rust) previenen estas inconsistencias durante la fase de análisis estático o compilación. Si se define una variable con tipo Entero, el editor de código (IDE) y el compilador detectarán el error inmediatamente e impedirán la ejecución del programa si se intenta asignar un valor que no corresponda al tipo explícito de la variable.

### La Solución: Type Hints en Python (PEP 484)
Desde Python 3.5, y con el objetivo de facilitar la creación de software robusto, mantenible y predecible en proyectos a gran escala, se introdujeron los **Type Hints** (Anotaciones de Tipos).
Es fundamental remarcar que, en Python, añadir anotaciones de tipo *no afecta el tiempo de ejecución ni altera el comportamiento dinámico básico del código*. Las anotaciones actúan primariamente como advertencias y documentación a nivel de código para los desarrolladores, brindando dos beneficios inmensos:

1. **Análisis Estático (Type Checking) con Mypy:** Permiten usar herramientas linter y verificadores de tipo formales como `Mypy`. Al ejecutar Mypy, este escaneará las anotaciones (type hints) y levantará errores similares a un proceso de compilación si encuentra que le has pasado un String a una función que espera un Integer, previniendo los errores antes del despliegue.
2. **Mejor autocompletado en los IDEs:** Dotan a editores, como VSCode o PyCharm, de la información exacta sobre qué tipo de objeto vive dentro de una variable, lista o diccionario. Así, el motor de autocompletado (IntelliSense) será sumamente preciso al sugerir y delinear métodos aplicables.
