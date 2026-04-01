# 📚 Mentoría Técnica: Variables y Tipos de Datos

## Tipado Dinámico pero Fuertemente Tipado
Python es **dinámicamente tipado** (no necesitas declarar si una variable es entero o string antes de usarla), pero a la vez es **fuertemente tipado** (una vez asignado como string, no puedes sumarle un número sin una conversión explícita o "Type Casting"). Esto previene infinidad de *bugs* silenciosos comunes en lenguajes como JavaScript o PHP.

### Conceptos Clave
1. **Primitivos Principales:** `int` (enteros), `float` (decimales), `str` (texto), `bool` (Verdadero/Falso).
2. **Mutabilidad:** Esto es una pregunta casi garantizada en cualquier entrevista técnica. 
   - *Inmutables* (no pueden cambiar su valor en memoria, se crea uno nuevo al modificarlos): `int`, `float`, `str`, `tuple`.
   - *Mutables* (pueden ser alterados "en el mismo lugar", ahorrando memoria y CPU): `list`, `dict`, `set`.
3. **Referencias:** Las variables en Python NO son "cajas" que guardan el valor. Son "etiquetas" que apuntan o referencian a objetos que viven solitarios en la memoria RAM.

### ¿Qué aprenderás en los scripts de esta lección?
Estudia la progresión. Empezaremos con sentencias muy casuales en el **Nivel 1 y 2**, para luego introducir colecciones y buenas prácticas en el **Nivel 3**, tipado estático opcional ("Type Hints" industriales) en el **Nivel 4**, y terminaremos con la gema de Python moderno: `Dataclasses` para modelado rápido y control de memoria ('is' vs '==') en el **Nivel 5**.
