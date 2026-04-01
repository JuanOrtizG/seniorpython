# Nivel 5 (Senior/Architect): Linters Inmaculados Asesinos Terminales (Mypy)

*Objetivo: Dotar a nuestro sistema de un Doberman Guardián Perro de Caza ciego en la Consola `Mypy` que destruya tu código y prohíba compilaciones si violas a sangre fría un `Type Hint` escrito del pasado.*

Como te hablé en niveles pasados, si tú escribes `edad: int = "texto Ciego"`, el código de Type Hint de Python 3 NO EXPLOTA. Solo te colorea de Rojo en Visual Studio, ¡pero la computadora de Producción ejecuta Ciega el Script y rompe al final logarítimico Ocular!

## La Búsqueda del Dobermán Asesino de RAM (MyPy Linter)
MyPy es una herramienta externa masiva global inventada originalmente por DropBox C++ Mítica para evitar sangrados y fallos pendejos en equipos de 1,000 mil programadores. 
No corre ni ejecuta lógica. MyPy simplemente Escanea tus textos como si fuera una Máquina Lectora Ocular de PDF Ciega. Y si descubre que tú prometiste un Entero pero le metiste String en algún punto del Laberinto Inmenso ciego... Dispara una alerta letal fallando el proceso continuo!.

### Invocación Físico-Teórica Matrix de Terminal!
Para usarlo necesitas descargarlo con Gestor Pip de Paquetes en entorno ciego:
```bash
pip install mypy
```

Luego, en vez de correr con comando ciego nativo tu programa Python normal `python miprograma.py`... mandas al Perro Guardia Doberman a auditar ciegamente el texto archivo de antemano!:

```bash
mypy mi_scrip_falso_degenerado.py 
```

**Si violaste algún Type Hint en el renglón 245 ciego, MyPy Escupirá Sangre de Linter:**
> *`mi_scrip_falso_degenerado.py:245: error: Incompatible types in assignment (expression has type "str", variable has type "int") [assignment]`*

### Modo Nivel DIOS (El Mandato The-Strict de Netflix)
Añade `--strict` al correr comando Mypy, y el sabueso te matará el archivo si osas escribir tan solo UN miserable variable vacía de tipado ciego degenerada sin los Dos Puntos `:`. Force a equipo usar Python como Java Asilado Absolutamente blindado 100% C++.
