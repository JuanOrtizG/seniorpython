# Nivel 5 (Senior/Architect): Defaultdict, Counter, y Hash Corporativo Superior
# Objetivo: Dejar de reinventar la rueda y desenvainar el poder oculto del módulo 'collections' 
# de la librería estándar de Python.

from collections import defaultdict, Counter
import time

# --- Píldora de Sabiduría Práctica 1 ---
# Falla clásica: Tratas de sumar "1" a la visita de un usuario, pero un "dict()" clásico explota (KeyError)
# si el usuario es virgen en el dict. 
print("---- DefaultDict: El Escudero Definitivo ----")

# Recibe una CLASE FÁBRICA. Le decimos `int`. Entonces si le piden un Usuario Nuevo que NO EXISTE,
# ella crea internamente ese usuario bajo demanda y su valor de base fábrica es 0 (Cero). Cero es el origen Int.
conteo_visitas_web = defaultdict(int) 

conteo_visitas_web["carlos69_ip"] += 1   # En dicta crudo esto daría KeyError brutal. Acá pasa mágico.
conteo_visitas_web["admin"] += 50

print("Las cuentas nacen y suman libremente solas:", dict(conteo_visitas_web))

# --- Píldora de Sabiduría Práctica 2 ---
# Falla clásica 2: Intentas saber qué elementos fueron los "Más aparecidos" en una lista infernal sucia.
print("\n---- Counter: El Dios de la Repetición Hash ----")

logs_crudos_masivos = [
     "WARNING", "OK", "ERROR_500", "OK", "OK", "WARNING", "FATAL"
]

# Internamente usa la lógica del módulo dict con hashing supersónico 
# en forma paralela. Cuenta todos los aparatos sin inmutarse ni ralentizar con fors de n2.
analitica = Counter(logs_crudos_masivos)

print("Reporte Al vuelo O(n):", dict(analitica))

# Te permite extraer matemáticamente "Los Top Rankeados" sin necesidad de ordenar y gastar CPU `sort() O(n log n)`
print("Extraer el rey indiscutible (Mas común):", analitica.most_common(1))
