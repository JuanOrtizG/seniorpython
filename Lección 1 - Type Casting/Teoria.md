# 📚 Módulo: Type Casting (Conversión de Tipos)

## Introducción al Type Casting
El "Type Casting" es la conversión (explícita o implícita) del valor de un tipo de dato a otro. 
Como viste en módulos anteriores, Python es un lenguaje de tipado dinámico pero **fuerte**, lo que significa que no realiza conversiones implícitas en operaciones no compatibles, impidiendo cosas como `"Tengo " + 5 + " Dólares"`. Debido a esto, en la arquitectura de software lidiarás con la necesidad constante de convertir datos cuando interactúas entre las distintas fronteras de tu aplicación (como la comunicación entre la base de datos, una API REST y el núcleo de Python).

### Consideraciones en un entorno profesional:
- **Conversión Explícita (Cast):** Uso directo de las funciones constructoras y clases base para transformar datos: `int()`, `float()`, `str()`, `dict()`, `list()`, `tuple()`.
- **Conversión de Estructuras:** Transformar colecciones enteras para aprovechar distintas propiedades, como, por ejemplo, convertir una lista a un `set` (conjunto) para eliminar elementos duplicados de forma eficiente.
- **Conversión de Objetos Personalizados:** En la ingeniería y el Domain Driven Design (DDD), podemos implementar métodos mágicos especiales (Dunder methods como `__str__`, `__int__`, etc.) en nuestras propias clases para definir cómo nuestros objetos deben representarse y convertirse a tipos nativos.
