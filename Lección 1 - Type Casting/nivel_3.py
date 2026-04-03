# Nivel 3 (Semiconsiderado): Listas, Sets y eliminación masiva de duplicatura
# Objetivo: Trasmutar Colecciones Inmensas de memoria en otra para adquirir los "poderes lógicos" prestados de su clase destino.

# Base de datos recibida de un Scraping a una Web con errores y registros reincidentes:
registros_sucios = [
   "ID-100", "ID-402", "ID-100", "ID-200", "ID-200", "ID-901"
]

print(f"Dimensión Base Lista Original Sucia: {len(registros_sucios)} items")

# Hack 1: Casting Set
# Los Sets tienen el superpoder funcional incorporado de que RECHAZAN matemáticamente todo duplicado que entre de su forma.
# Transmutar la lista a un Set automáticamente asesina todas las repeticiones al vuelo.
filtro_purificado = set(registros_sucios)

# Hack 2: Re-Casting Listo para envío a otra base.
# Los sets no tienen "orden", no te aseguran indexaciones [1]. Si necesitamos inyectarlo
# a un reporte que dependa del orden, volvemos a lanzar su esencia convertida a Lista o Tupla.
reporte_limpio_ordenable = list(filtro_purificado)
reporte_limpio_ordenable.sort()  # Aprovechamos un método de listas disponible.

print(f"Dimensión y Pureza Absoluta tras el Multi-Casting list(set()): {reporte_limpio_ordenable}")
