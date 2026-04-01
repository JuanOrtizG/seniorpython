# Nivel 4 (Advanced): Callable Types y Recursión
# Objetivo: Modelar funciones como parámetros en el Tipado Estricto de Arquitectura y funciones bucleadas.

from typing import Callable

# 'Callable[[tipos de parametros], tipo de retorno]' le dice al editor que
# esta variable espera RECIBIR OTRA FUNCIÓN como inyección (Patrón Inversion of Control básico).
def ejecutor_condicional(funcion_externa: Callable[[str], str], mensaje: str, ejecutar_ahora: bool) -> None:
    """Ejecuta y delega una función extraída desde el exterior solo bajo autorización."""
    if ejecutar_ahora:
        # Envolviendo y detonando la función inyectada
        resultado = funcion_externa(mensaje)
        print(f"[Core] Resultado delegado interceptado: {resultado}")
    else:
        print("[Core] Operación desestimada, bypass activado.")

# Esta es nuestra función "Dummy" que meteremos como cartucho
def cifrar_texto(texto: str) -> str:
    """Voltea un string para cifrarlo visualmente."""
    return texto[::-1] # Slice inverso


print("--- 1. Inyección de Funciones ---")
# ¡Pasamos 'cifrar_texto' sin los paréntesis '()' !
# Si usamos paréntesis la ejecutamos, sin ellos la pasamos como un "Objeto Cartucho".
ejecutor_condicional(cifrar_texto, "Mensaje de Alto Secreto", ejecutar_ahora=True)


print("\n--- 2. Recursividad ---")
# Una función recursiva es aquella que SE LLAMA A SÍ MISMA infinitamente hasta topar con un "Caso Base".
# Ojo: Es hermoso, pero consume memoria en la Pila de Llamadas (Stack). No abuses!
def cascada_reversa(numero: int) -> None:
    print(f"Nivel actual: {numero}")
    
    # Caso Base: Alerta de frenado, evita la muerte del programa
    if numero <= 1:
        print(">> Cascada alcanzada, impacto en tierra.")
        return 
        
    # Recursión: Llamándose a ella misma restando 1.
    cascada_reversa(numero - 1)

cascada_reversa(5)
