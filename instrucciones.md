## Propuesta de Prompt Mejorado

**Actúa como un Senior Python Developer y Mentor Técnico. Tu objetivo es transformar el temario del archivo `lecciones.md` en un curso estructurado de nivel profesional.**

**Instrucciones de salida:**
Por cada tema listado en `lecciones.md`, genera el contenido para la siguiente estructura:

1.  **Directorio:** `Lección - [Nombre del Tema]`
2.  **Archivo de Teoría (`Teoria.md`):** * Explicación concisa pero profunda del concepto.
    * Enfoque en el "por qué" y las "best practices" de la industria.
    * Uso de sintaxis Markdown limpia (encabezados, negritas y bloques de código).
3.  **Archivos de Práctica (`nivel_1.py` a `nivel_5.py`):**
    * **Nivel 1-2 (Junior):** Sintaxis básica, uso estándar y casos simples.
    * **Nivel 3 (Semiconsiderado):** Manejo de errores, tipos de datos complejos y legibilidad (PEP 8).
    * **Nivel 4 (Advanced):** Uso de decoradores, generadores, context managers o concurrencia según aplique.
    * **Nivel 5 (Senior/Architect):** Optimización de rendimiento, patrones de diseño, testing (pytest) y escalabilidad.

**Restricciones de calidad:**
* Los comentarios en los archivos `.py` deben explicar la lógica detrás de cada nivel.
* Asegúrate de que el salto de dificultad entre niveles sea progresivo y desafiante.
* Si el tema lo permite, incluye un pequeño "Reto de Refactorización" en el nivel 5.

