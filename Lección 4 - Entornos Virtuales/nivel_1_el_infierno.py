# Nivel 1: Entendiendo la Carpeta Global de Paquetes
# Objetivo: Observar dónde instala Python por defecto las librerías cuando no usamos entornos virtuales.

import site

# Vamos a imprimir la ruta donde tu sistema base (Windows/Mac/Linux)
# guarda la carpeta compartida 'site-packages'. Aquí es donde van a parar
# las instalaciones globales de pip (ej. pip install pandas), mezclando
# las dependencias de todos tus proyectos si no usas aislamiento.

rutas_globales = site.getsitepackages()

print("--- 1. Carpeta Central Global de Python ---")
print("=> Si instalas paquetes sin un entorno virtual, se guardarán aquí:")
for nro, directorio in enumerate(rutas_globales):
    print(f"[{nro+1}] {directorio}")

print("\n--- 2. Conclusión ---")
# Si vas a esa ruta en tu explorador de archivos, verás todas las librerías 
# instaladas globalmente. En los siguientes niveles, veremos cómo crear 
# entornos virtuales para que cada proyecto tenga su propia carpeta de 
# librerías aislada, evitando que sobreescriban o generen conflictos 
# con esta instalación base.
