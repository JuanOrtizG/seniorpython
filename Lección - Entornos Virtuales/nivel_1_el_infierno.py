# Nivel 1 (Junior): Entendiendo la Suciedad del Path Nativo
# Objetivo: Ver con tus propios ojos DÓNDE guarda un Python desnudo Global ciegamente los paquetes mal usados arriesgadamente que se pisotean en conflicto infernal.

import site
import sys

# Vamos a escanear a ciegas en O(1) inmensamete veloz dónde tu computadora Windows Base/Mac Base ocultan la carpeta 
# inmensa compartida 'site-packages' que almacena todas las porquerías y librerías PIP de todos tus proyectos mal diseñados pasados.

ruta_inmensa_de_basura_global = site.getsitepackages()

print("--- 1. Bóveda Central De Basura Compartida de tu SO OS (Global) ---")
print("=> La Caja Fuerte Nuclear está ocultamente encadenada y secuestrada en esta ruta de este disco:")
for nro, directorio_oscuro in enumerate(ruta_inmensa_de_basura_global):
    print(f"[{nro+1}] .::::. {directorio_oscuro}")

# Si abrieras a ciegas en tu Explorador de Windows y navegaras forzadamente copiando y pegando a esta ruta de ahí arriba, verías cientos de y cientos de carpetitas infinitas sueltas amarillas. Cientos y miles de paquetes de todos tus proyectos de tu vida peleando sucias revindicando el espacio compartido físico al mismo microsegundo.

print("\n--- 2. Entendiendo la Arquitectura del Aburrimiento y Sangrado Ciego (Solución) ---")
# Cuando estemos en los próximos NIVELES y hagamos lo sagrado ('Crear una Pecera Virtual Entornal'),
# Todo el código y PIP bajado a ciegas se instanciará a vivir aisladamente al rincón del mismo proyecto que estas. No aquí centralmente!
