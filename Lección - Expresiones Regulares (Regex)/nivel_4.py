# Nivel 4 (Advanced): La Extracción Sub-Dimensional y Precisa Quirúrgica (Grupos Paréntesis '()')
# Objetivo: Diseccionar variables de fondo de una misma trampa envolvente a ciegas.

import re

# RETO DE FANG CORPORATIVE: Tienes Millones de log de usuarios. Necesitas extraer, desensamblar, desglosar e independentizar el (Código de País), apartándolo salvajemente del (Número Teléfono Oculto).

datos_hakeados_os = "Mis números base de la india (+91) 90050012, y otro europeo rarísimo (+44) 607812"

# LA TRAMPA CEBOLLA (Agrupación Capturadora Sub-Dimensional con `( )` ):
# Los Paréntesis en RegEx C-Python NO SON caracteres normales para buscar humanamente (Toca escaparles con `\` si buscas paréntesis tipográficos ciegos).
# Los Paréntesis normales limpios actúan como "Canastas Internas Clasificatorias Asiladas". 

# \+(\d+)   => Canasta Fina No. 1 !! (OJO: Buscamos el signo MÁS `+` real escapándolo `\+` para que la pc no crashee. Luego, ENCERRAMOS el `\d+` entre CANASTA Paréntesis '()'. ¡Este es el Códigito extraído limpio inmaculado de país!) 
# \) \s?    => El paréntesis Cerrador escapado tipográfico y un ignorador de espacio fantasivo si existiera duda de él.
# (\d+)     => La Canasta Ocular No. 2! (La cifra final larguísima telefónica aislada que atraparemos de lado)
patron_cebolla_diseccion = r"\+(\d+)\)\s?(\d+)"

print("--- Desplazamiento Analítico Multi-Seccional Cazar Grupo ---\n")

# Para iterar cazadores complejos como 'findalls' pero obtener los tesoros Viejos Match Objects Complejos Subyacentes, usamos interacciones 'finditer()' (Como los generadores yields Nivel pasados).
itera_matchs_completos = re.finditer(patron_cebolla_diseccion, datos_hakeados_os)

for cazador_match in itera_matchs_completos:
     # MAGIA: .group(0) Tira EL COMPLETO HALLAZGO GENERAL ABSOLUTO unificado y asqueroso bruto.
     hallazgo_crudo = cazador_match.group(0) 
     print(f"[+] Localizado Bloque Bruto: [{hallazgo_crudo}]")
     
     # MAGIA REAL: ¡¡Le podemos ordenar devolver solo mi Canasta Número 1 interna dividida (El Pais Fino)!!
     pais_puro_diseccionado = cazador_match.group(1)
     
     # O la Canasta Fina numero 2 Separada.
     nro_telefono_diseccionado = cazador_match.group(2)
     
     print(f"      -> Desensamble: ID-PAÍS Extraccion {pais_puro_diseccionado} | NUMBER-TRACK {nro_telefono_diseccionado}")

# Nota Avanzada: Usar .group() vacío trae CERO (El absoluto bruto completo).
