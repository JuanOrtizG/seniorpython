# Nivel 5 (Senior/Architect): Interfaces de Indexación (Hacking Total de Corchetes Subyacentes)
# Objetivo: Retorcer a la clase vacía convirtiéndola mágicamente en indexable como String / Iterable simulando Arrays a medida extrema pura O(n) iteradora inmaculada.

class EscramblerEncriptadoCorporativo:
    """Clase que es una palabra cifrada subyacente que NO EXPONE su corazón directamente a Listas ni Mueve sus punteros de array globales fácilmente."""
    def __init__(self, key_secreta_absoluta):
        self._blob_core_string = key_secreta_absoluta

    # EL PROTOCOLO DEL CORCHETE NATIVO [Item]
    def __getitem__(self, index_corchete_llegado):
        # ¿Alguien hizo Array[2]? En vez de estallar horriblemente con 'Objeto Clased is no Subscriptable Arrays'... Interrumpiremos la comunicación por C++.
        print(f"  ->[Audit-Track Interno Dunder __getitem__]: Interceptado intento de acceso manual por index a la posición [{index_corchete_llegado}].")
        
        # Validaciones Seguristas
        if isinstance(index_corchete_llegado, slice):
             print("  -> ¡Alarma Dunder!, Usaron sintaxis de Corte Slicing `[a:b]`. Se concede el Ruteo.")
             # Podemos devolverle sin drama el trozo (El string maneja slices de forma libre nativamente por herencia).
             return self._blob_core_string[index_corchete_llegado]
             
        if index_corchete_llegado >= len(self._blob_core_string):
             raise IndexError("Salida del Abstraccional Index. Abortado.")
             
        # Si fue limpio ciego numerico:
        # Aquí el Arquitecto (Tu) puede Mutar el resultado para Encriptarlo aún a peor de la forma loca y devolverle algo mentiroso al Usuario o decodearlo en MicroServicios!. Ocultación pura.
        caracter_pescado = self._blob_core_string[index_corchete_llegado]
        return caracter_pescado.upper() # Devuelve todo adulterado transformado y mutado en Upper a fuerzas


# --- MAGIA PURA EMPRESARIAL ---
caja_negra = EscramblerEncriptadoCorporativo("codigo_omega")

print("--- Consultas por Brackets Aisladas ---")
# El Junior inocente cree que está metiéndose a un array... Pero está disparando el Log de Audit track mío clandestino del Dunder a gusto!.
print("Resultado Índice Inyectado[3]: ", caja_negra[3])

print("\n--- ¡Hackeo de Bucle Iterativo Automático! ---")
# COSA LOCA: El bucle inmenso `for... x... in..` de Python ESTÁ PROGRAMADO EN 'C' nativo del Kernell, para que llame 1 por 1 al `__getitem__[0]`, `[1]`, hasta que reciba un IndexError dictaminado.
# Como reescribiste GetItem Dunder hace unos minutos y no explota, de repente... Sin hacer NADA DE ESFUERZO tu clase Entera SE ACABA DE CONVERTIR EN ITERABLE EN UN BUCLE INFINITO LISTO!!!.
print("Recorriendo por Iterador Fornativo (Que consumirá al GetItem Ciegamente del 0 al infinito por turnos):")
for letrica_iterada in caja_negra:
    print(letrica_iterada, end="-")
print("\n[Operación Universal Concluida Exitosamente]")
