# Nivel 2 (Junior): Cacería de Manada Masiva (re.findall) vs Evaluador Exacto Fijo Frontal (re.match).
# Objetivo: Diferenciar los buceos de "Extraer múltiples hallazgos sin parar", y las directivas de seguridad para "Comprobar tajantemente el inicio blindado de un texto".

import re

texto_hinchado_contactos = "Te dejo mi info a admin_1X@mail.com pero si revienta avísame urgente ciegamente a soporte_secundario-90@empresa.org. Adios rey! "

print("--- 1. Cacería Find-All Extensiva de Tramos ---")

# EL PATRÓN A RESOLUCIÓN:
# \w+    =>  Busca que haya 'Una inmensa cantidad repetidas infinítas O mínimamente Una' y variadas combinatorias Letras o Números Base.
# @      =>  Y Que a base forzosa esté pegado inyectado junto a una Arroba Literal '@'.
# \w+    =>  Seguido de OTRA infinita de combinatoriedad ciega Letras.
# \.     =>  A fuerzas seguido de un '.' Punto textual Divino Literal (Ojo Crítico Arquitecto!: El punto normal '.' en Regex es un Comodín Universal Supremo que se come al mundo. Si quieres un punto ortográfico normal puro humano, debes cancelar su brujería e ignición mágica anteponiéndole un blindaje Slash `\.` obligatorio).
# \w+    =>  Cerrando Con otra masividad de letras/com final.
comisario_patron_correo_limitado = r"\w+@\w+\.\w+"


# findall EXPLOTA EL JUEGO: No frena a la primer coincidencia cazada como lo hacía 'search()'. El destroza la mina entera buceando al abismo sacando TODO listado y empaquetándolo lindo en Array crudos!.
todos_los_correos = re.findall(comisario_patron_correo_limitado, texto_hinchado_contactos)
print(f"Sabueso Extractivo Masivo Localizado -> {todos_los_correos}\n")


# --------------------------------

print("--- 2. Directiva Defensiva Match Inquebrantable (Match VS Search) ---")

texto_malicioso = "123_Malware Inicia y luego hola"

# Match() no bucea y baja ni navega buscando internamente... Match Evalúa forzosamente a Sangre Fría SI la frase ARRANCA Y ACUÑA desde el micro_Index '0' Exacto con esa misma forma impuesta. Si falla la primera letra en encajar, ABORTA todo el objeto falsamente!.
rastreo_match_agresivo = re.match(r"hola", texto_malicioso) 
rastreo_search_clasico = re.search(r"hola", texto_malicioso)

print(f"Evaluador Estático de Front Iniciative MATCH(): Fallido Nulo Indiscutible => [{rastreo_match_agresivo}]")
print(f"Evaluador Dinámico Buscador SEARCH()        : Logrado A la mitad => [{rastreo_search_clasico.group()}]")
