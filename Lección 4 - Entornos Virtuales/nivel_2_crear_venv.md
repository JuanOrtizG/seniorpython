# Nivel 2: Creando el Entorno Virtual (`venv`)

*Objetivo: Ejecutar el comando estándar de Python para instanciar un entorno virtual limpio en la carpeta de un proyecto.*

Para evitar instalar dependencias de forma global, la práctica correcta es dirigir tu terminal a la carpeta raíz de tu propio proyecto y crear un contenedor aislado.

Una vez allí, ejecuta el siguiente comando estructural:

```bash
# Invocamos el módulo integrado 'venv' de Python para crear una carpeta local llamada 'venv'.
python -m venv venv
```

### ¿Qué hace este comando localmente?
El comando crea físicamente una nueva carpeta con el nombre `venv` (puedes nombrarla de otra manera, pero `venv`, `env` o `.venv` son los estándares y convenciones de la industria).

Dentro de esta carpeta **no debes tocar ni modificar nada de sus binarios manualmente**. Python acaba de construir allí subcarpetas (`Scripts`, `Lib`, etc.) armando una copia "limpia" y aislada de los ejecutables vitales de Python y de la herramienta `pip`. Tu proyecto ahora tiene un intérprete y contexto totalmente independientes a los que tengas ya instalados a nivel de Sistema Operativo.
