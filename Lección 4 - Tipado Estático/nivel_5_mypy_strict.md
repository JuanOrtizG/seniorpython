# Nivel 5: Análisis Estático de Código con Mypy

*Objetivo: Integrar una herramienta de análisis estático (Mypy) para verificar la consistencia de los tipos de datos antes de la ejecución del código, previniendo errores en producción.*

Como vimos en los niveles anteriores, la sintaxis de **Type Hints** en Python es meramente informativa en tiempo de ejecución. Si escribes `edad: int = "texto"`, la ejecución nativa de Python ignorará la anotación y asignará la cadena de texto a la variable. Tu editor de código (como Visual Studio Code) te mostrará una advertencia visual, pero el programa se ejecutará de todas formas y podría causar un fallo (crash) inesperado más adelante si el código asume que tiene un número y trata de hacer operaciones matemáticas con él.

## Introducción a Mypy

Mypy es un escáner/analizador de tipos estáticos para Python. Su propósito principal es revisar tu código fuente detalladamente para detectar esas inconsistencias de tipos *antes* de que el programa siquiera comience a ejecutarse. Fue desarrollado originalmente (con apoyo de Dropbox) para proveer la seguridad del tipado fuerte de lenguajes como C++ o Java en la simplicidad de Python, ayudando a los equipos a mantener y escalar proyectos enormes.

Mypy no ejecuta tu código ni cambia cómo funciona. Simplemente lo analiza. Si detecta, por ejemplo, que estás regresando un `str` en una función donde prometiste que la salida sería un `int`, arrojará un error deteniendo el proceso de verificación.

### Instalación y Ejecución

Para utilizar Mypy, primero debes instalarlo en tu entorno a través de `pip`:

```bash
pip install mypy
```

Una vez instalado, antes de correr tu script nativamente con `python mi_script.py`, vas a enviarlo a revisar auditándolo con el comando `mypy`:

```bash
mypy mi_script.py 
```

**Si violaste alguna regla de tipado (por ejemplo en el renglón 245), Mypy lanzará un reporte de error detallado:**
> *`mi_script.py:245: error: Incompatible types in assignment (expression has type "str", variable has type "int") [assignment]`*

Esto te obliga amablemente a arreglar el error en el momento, previniendo que código defectuoso llegue a las etapas de producción.

### El Modo Estricto (`--strict`)

En entornos empresariales u orientados a alta calidad arquitectónica, lo ideal es forzar a Mypy a ser implacable con el flag `--strict`:

```bash
mypy --strict mi_script.py
```

Al utilizar esta bandera, Mypy habilita absolutamente todas sus opciones de rigurosidad. Exigirá, entre muchas cosas, que **todas** las funciones tengan definido su tipo de retorno, que todas las variables tengan un `Type Hint` claro (nada de dinámicos ocultos), y no permitirá código que escape a la verificación. Es el estándar de oro para el desarrollo moderno en Python profesional.
