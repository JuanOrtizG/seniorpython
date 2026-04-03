# 📚 Módulo: Hash Tables (Tablas Hash y Diccionarios)

## El Algoritmo Santo Grial de las Ciencias de la Computación: O(1)
Imagina buscar en una estantería de un millón de carpetas buscando "Archivos de Pablo". Si usas una lista (`Array`), la computadora tiene que recorrer desde el 1 hasta el 850.000 para encontrar a Pablo. Tardaría muchísimo (O(n)). Pero si usamos una *Tabla Hash*, puedes ir ciego, pedir "Pablo", y recibir la carpeta en exactamente `CERO` microsegundos de búsqueda (O(1)). 

En Python, la Tabla Hash nativa y altamente optimizada por debajo y a nivel núcleo C-Python **es el Diccionario `dict` `{}`.**

### Mecánica (¿Magia Negra Matemática?)
¿Cómo se consigue que buscar tome cero tiempo?
1. Escribes una Clave (String) ejemplo: "Pablo".
2. La cadena "Pablo" viaja a traves de una Función **Matemática Hash**.
3. Esa función criptográfica revuelve las letras, las suma a nivel binario, y **devuelve un número enteramente único y predecible**: Ej: `2553`.
4. El sistema va al Banco de memoria `2553` físicamente e incrusta los datos ahí.
5. Cuando quieras buscar, como tú sabes el nombre y ese nombre siempre se convierte en `2553`, Python no busca... Python viaja en auto directamente a esa dirección. Es la cúspide divina del rendimiento algorítmico y del Big Data.

### Temario del Código:
- **Nivel 1:** Uso dict base.
- **Nivel 2:** Destapando la Función Hash Mágica en ti.
- **Nivel 3:** Crear nuestra estructura Hash Tabla Manual Clásica.
- **Nivel 4:** Colisiones "Chaining" (¿Qué pasa si 2 llaves derivan matemáticamente al mismo Banco?).
- **Nivel 5:** Estructuras Advanced: `defaultdict` y Hashing corporativo O(1).
