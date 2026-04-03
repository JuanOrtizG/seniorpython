# Nivel 3 (Semiconsiderado): Absorbiendo Universos Absolutos (*args, **kwargs)
# Objetivo: ¡Un Decorador Mágico que CUALQUIER OTRA FUNCIÓN DE CUALQUIER TAMAÑO (Y CON CUALQUIER NRO INFINITO DE ARGUMENTOS) pueda ponerse su chaqueta impunemente sin romper nada jamás de los jamases y adaptarse!

import time

# RETO LETAL E INFRANGIBLE: En el archivo del nivel 2, fallamos espantosamente en algo Arquitectónico. 
# Si la función decorada intentara recibir parámetros vitales, como `comprar(cant_entradas, precio)`, el tonto de 
# nuestro decorador hubiera ESTALLADO porque su sub-gusano interno `clandestina_wrapper()` no estaba diseñado 
# logarítmicamente para aguantar esos dos o tres extraños huecos de valores... Estaba "Vacío" por mi culpa. Ciego.

# LA SOLUCIÓN UNIVERSAL INFINITA:
def cronometrador_audit_maestro_velocimetral(funcion_base):
    
    # 1. Empapamos y blindamos el Wrapper internamente con el inmenso infinito Agujero Negro del Lenguaje: *args, **kwargs.
    # Así, no le importa ya ni si la funcion del usuario pide CERO parámetros en la base, o si pide 80 Mil variables de la base, el Wrapper se las engulle o las pasa directo y se adapta camaleonicamente inmaculado!.
    def mutador_wrapper_infinito_caos(*args, **kwargs):
        
        tiempo_start_ms = time.time()
        
        # 2. Desglosamos desempacando masivamente esas cosas ciegas a la base operadora natural para que prosiga como agua fluyendo sin interconectores ni bloqueos!
        resultado_salida = funcion_base(*args, **kwargs)
        
        # CÓDIGO FINAL DE AUDITORIA CRONOMÉTRAL VIVO (El Decorador hace lo suyo extra calculando los ticks en segundos de tu pc Base)
        tiempo_end_ms = time.time()
        distancia = tiempo_end_ms - tiempo_start_ms
        print(f"\n[⏱️ Benchmark Auditado de Python Core Sys]: La función universal '{funcion_base.__name__}' quemó letalmente el proceso en {distancia:.5f} seg de CPU.")
        
        # 3. Y el Retorno Inmaculado (Para que si la func original tenía un Return real, no se pierda en el decorador para el de afuera que lo llamo)
        return resultado_salida
        
    return mutador_wrapper_infinito_caos


# --- IMPLEMENTANDO A VOLUNTAD INFINITA A CIEGAS CAMALEONICAMENTE ---

@cronometrador_audit_maestro_velocimetral
def ciclo_gigante_pobre(num_maximo_llegada):
    print(f"Me solicitaron contar hasta inmaculadamente los '{num_maximo_llegada}' iterativamente:")
    enorme = [x ** 2 for x in range(num_maximo_llegada)]
    return len(enorme)


@cronometrador_audit_maestro_velocimetral
def peticion_sin_argumentos():
     print("Yo de forma rara, no necesito variables argumentos para operar logaritmos, solo duermo 2 s... ZZzz")
     time.sleep(1)
     return True


print("--- Prueba Testeo Asimétrico Dual Camaleón del Benchmark Universal ---")
res_1_infinito = ciclo_gigante_pobre(8_000_000)
peticion_sin_argumentos()

# ¿Sientes la belleza extrema O.O? Has Creado un cronómetro inmaculado decorable a ciegas para cualquier código futuro de la empresa que sea!. DRY Extremo y puro.
