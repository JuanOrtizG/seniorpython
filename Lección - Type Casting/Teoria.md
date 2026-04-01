# 📚 Módulo: Type Casting (Conversión de Tipos)

## Transmutación de Datos (El Casting)
El "Type Casting" es la conversión explícita o implícita de variables de un tipo de dato formativo a otro. 
Como viste en módulos anteriores, debido a que Python blinda la seguridad impidiendo cosas como `str("Tengo") + int(5) + str("Dólares")`, en tu arquitectura muchas veces lidiarás con la constante necesidad de alinear la tipografía nativa entre fronteras (como el límite entre la Base de datos, API REST Web y el Núcleo Python).

### Tipos a considerar en un entorno Professional:
- Conversión por coerción estricta (Explícita) mediante las clases base: `int()`, `float()`, `str()`, `dict()`, `list()`, `tuple()`.
- Metamorfosear listas completas para desvanecer componentes duplicados gracias a las mecánicas de los diccionarios o Sets.
- En la ingeniería y el Domain Driven Design (DDD), enseñar a nuestros poderosos Objetos Python a disfrazarse y autoconvertirse al tipo de dato en la consola (Lo tocaremos con Dunders).
