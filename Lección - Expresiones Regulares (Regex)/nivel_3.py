# Nivel 3 (Semiconsiderado): Rangos Sub-Conjuntistas Modificados ([]) y Límites Fronterizos Limpios.
# Objetivo: Diseñar una trampa sofisticada capaz de apilar en conjuntos lógicos restrictivos dictando las mayúsculas o longitudes extremadas de letras fijas.

import re

# RETO DE AUDITOR DE BD: Validar si Placas y Tarjetas vehiculares de España dudosas tienen formato lícito (3 Letras siempre MAYÚSUCALAS ineludibles, guión, 4 números estáticos obligatorios y absolutos.)

texto_tráfico_db = "El coche DBG-1284 pasó el peaje, pero el de atrás dxa-12 Aceleró. Y una fuga final a XXY-90082... Extraño ABC-0001!"

# LA TRAMPA SOFISTICADA:
# [A-Z]       => Los corchetes cuadrados significan "Conjunto Inclusivo Exclusivo Unilateral". Caza y acepta 1 carácter, siempre y cuando SÓLO viva atrapado entre la "A impía mayúsucula" hasta la "Z". Letras Minúsculas (a, b) causarán asqueo y rechazo!.
# {3}         => Modificador Cuantificatorio Rígido. No es '?' infinitos... es un candado cerrado y forzado: 'Exclusiva y dictaminalmente quiero este patrón repetido TRES VECES SEGUIDO ni 1 mas ni 1 menos'.
# -           => El guión medio simple textual asilado.
# \d{4}       => Números absolutos, cerrados con llave limitante de TAMAÑO a CUATRO números ciegos infinitos en tope. Limpio.

patron_placas_policial = r"[A-Z]{3}-\d{4}"

print("--- Extracción Filtrado Fino Avanzado Ocular Set Limit ---")

placas_halladas = re.findall(patron_placas_policial, texto_tráfico_db)

# El sabueso no tomará de víctima 'dxa-12' porque eran minúsculas prohibidas corruptas.
# No tomara tampoco la 'XXY-90082' pues se pasó la candada fronteriza {4} dígitos abarcatoria extendiéndose desorbitadamente corrupta!.
print(f"Métrico de Control Aduanero Lícito. Placas Purgadas de Sistema: {placas_halladas}")


print("\n--- INVERSA DEL CONJUNTO COMPLEMENTARIO ---")
# ¿Y si quieres atrapar "CUALQUIER LOCURA DE TEXTO EXTRAÑA, ¡MENOS LOS NÚMEROS! (Exclusión pura negativa)"
# Insertas el sombrero mágico Cirscunflejo `^` ADENTRO del Corchete Inicial: `[^... ]`

# Saca todo asquerosamente, A EXCEPCIÓN DEL RANGO Y LETRAS `A-Z, a-z, 0-9 y Espacios`. Destilará los Símbolos alienígenas Puros.
patron_filtro_impuro = r"[^A-Za-z0-9\s]" 

texto_vandalizado = "Las gallinas comen #@ !! en el %$# corral."
extraccion_basura_sucia = re.findall(patron_filtro_impuro, texto_vandalizado)

print(f"Basura extraída a ciegas sin listarla manual: {extraccion_basura_sucia}")
