# 📚 Módulo: Manejo de Excepciones

## EAFP vs LBYL
La cultura de Python destila una regla arquitectónica vital: El principio **EAFP** ("Es más fácil pedir perdón que permiso") domina infinitamente por encima del viejo modo en C++ **LBYL** ("Míra todo antes de saltar"). 

En lenguajes pesados, si vas a leer un archivo, gastas líneas de código usando `if existe()` y luego `if tengo_permisos()`. En Python, simplemente te lanzas a intentar abrir el archivo (`try:`) y si la base de datos devuelve un fallo, "pides perdón" y lo atrapas elegantemente en bloque (`except:`). Esto genera código ridículamente más rápido y directo al grano.

### ¿Qué aprenderás aquí?
- **Nivel 1:** Cómo funciona un bloque silenciador `try / except`.
- **Nivel 2:** Trampeo múltiple e insumos de Error (Bautizando a los fallos como variables).
- **Nivel 3:** La Santísima Trinidad del Control (`else` y `finally`).
- **Nivel 4:** Detonar errores propios para proteger al sistema proactivamente (`raise ValueError`).
- **Nivel 5:** Ingeniería inversa: Crearemos nuestras propias clases heredadas de Errores Corporativos para modelar sistemas escalables.
