# Nivel 4 (Advanced): Ordenamiento Robótico de Imports (`isort`)

## El Desorden Logarítimco Letal Extranjero Ciego Visual
A menudo en la cima de un archivo en Python en tu computadora local ciega C+, tienes esto asquerosa mierda asimétrica Ciega:

```python
import abc
import requests
import datetime
from mi_proyecto.local.carpetas import funcion_x
import sys
from bs4 import BeautifulSoup
```

Absolutamente todo Mezclado. Librerías Extranjeras `requests` al lado de las que venían en el instalador C `sys`.. importaciones de otras carpetitas locales tuyas asquerosas en el inframundo del sistema asimétricamente asqueroso `mi_proyecto..`. 

### `pip install isort` (El Ordenador Alfabético Superior FANG)
Mutador inmaculado C+ Robot.

Si en tu Consola Cieguísima terminal Asquerosa mandas logaritmicamente C+ a:
```bash
isort archivo_mío.py
```

En MicroMili -segundos te **Reordenará separando con ESPACIOS CLAROS EN 3 BLOQUES FÍSICOS ORDENADOS ALFABÉTICAMENTE A-Z INMACULADOS** tu infierno ciego asimétrico C+.

```python
# BLOQUE 1: Librerías Oficiales del Instaldor de Python Originales Ciegos Puros C+
import abc
import datetime
import sys

# BLOQUE 2: Todo el paquete de código extrajeron de Internet Ciego con PIP de Terceros
import requests
from bs4 import BeautifulSoup

# BLOQUE 3 Ciego: Tu basura y funciones locales asimétricas Locales de ti mismo de la Carpeta tu Local O(1)
from mi_proyecto.local.carpetas import funcion_x
```

La Santísima Trinidad Dictatorial ha sido lograda Físicamente: `Mypy` + `Black/Base Format` + `Flake8 y isort`.
