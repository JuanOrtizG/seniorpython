# Nivel 1 (Junior): El Ojo Analítico y la Letra Raw (re.search)
# Objetivo: Introducir la librería Base C-Python import 're' y la obligatoriedad de inyección de Cadena Cruda Raw r" " en los patrones.

import re

# El inframundo del texto a minar
datos_paciente = "Reporte #50A2X: Ingresado paciente en Urgencias a las 18:30pm con código rojo."

# EL PATRÓN FILTRADOR DEL SABUESO BÚSQUEDA BÁSICA:
# ¿NOTASTE EL PREFIJO EN LA VARIABLE TEXTO  `r"..."`?
# 'r' significa Raw String (Cadena Cruda Natival). Como los comandos de Regex usan la barra '\d' a borbotones...
# El núcleo Python podría confundirse creyendo tontamente que es el famoso enter '\n' o el salto '\t' quemado en la string. 
# El Raw 'r' blinda y congela la string evitando que Python ejecute mágicamente los '\', y permite que el modulo RegEx actúe libremente analíticomente sobre las barras.

comisario_patron = r"\d\d:\d\d" 
# Leyendo El Comisario en español plano: "Exijo 1 maldito y mísero Dígito, seguido al microsegundo de Otro Dígito. Exigo impíamente de remate e intermediario 1 símbolo literal de Dos Puntos ':', seguido sin dudarlo a 1 Digito y finalmente mi último Dígito Final."

print("--- 1. Caza Superficial Ciega (re.search) ---")
# Search bucea secuencial de inicio a fin. Y si encuentra un rastro afirmativo y fidedigno, se abalanza y PARE a la de primera deteniéndose cortando el ciclo.
hallazgo = re.search(comisario_patron, datos_paciente)

# El output visual general 'hallazgo' devuelve un misterioso "Match Object" oscuro.
print(f"Señales Vitales Obtenidas: {hallazgo}")

if hallazgo:
    # Para acceder al jugo real del texto encontrado, SIEMPRE utilizamos la llamada .group() sobre el O.B.J.
    texto_puro_extraidisimo = hallazgo.group()
    
    # También nos puede revelar EN QUÉ POSICIÓN Ciega (Indexes numéricos) atrapó a su presa exactamente en RAM!.
    posicion_trampa = hallazgo.span() 
    
    print(f"\n=> ⏰ CAZA COMPLETADA: Detectamos un Patrón coincidente Letal Formato Horario: [ {texto_puro_extraidisimo} ]")
    print(f"=> En los oscuros abismos de Index base: {posicion_trampa}")
else:
    print("=> ☠️ Fracaso... El patrón enroscado del Regex devolvió Nulidad Abismal sin coincidencias.")
