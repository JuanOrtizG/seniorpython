# Nivel 3 (Semiconsiderado): Múltiple Ramificación (Fibonacci Ciego) y Explosión
# Objetivo: Ver el problema inmenso del O(2^n) al que te arrastra ser descuidado en Recursión Múltiple.

# La famosa Secuencia dorada donde el número actual se forma sumando a sus 2 hermanos Anteriores:
# 0, 1, 1, 2, 3, 5, 8, 13, 21, 34...

def sec_fibonacci_pesadilla(n: int) -> int:
    # Condicional de Parada en Fondo
    if n == 0: return 0
    if n == 1: return 1
    
    # MAGIA DE RAMIFICACIÓN DOBLE (Árbol Explosivo)
    # A diferencia de lo que vimos antes, nuestra función no invoca y clona A UNA variante de ella misma... 
    # Obliga a invocarse e infestar LA RAM A DOS VARIANTES a la vez en esta misma línea!
    return sec_fibonacci_pesadilla(n - 1) + sec_fibonacci_pesadilla(n - 2)


print("--- Ejecutando Patrón Dorado... ---")

# Para calcular el puesto 5 de Fibonacci (el número 5), la computadora 
# tuvo que clonar y ejecutar a la función 'sec_fibonacci' repetidas 15 VECES internamente!.
# Para calcular el puesto 40 de Fibonacci... la computadora la llamará ¡200 MILLONES DE VECES! congelando el servidor y quemando el procesador en bucles inútiles.

posicion_objetivo = 10
valor_generado = sec_fibonacci_pesadilla(posicion_objetivo)

print(f"El valor de la capa '{posicion_objetivo}' en la espiral matemática dorada concuerda con ser el Número: {valor_generado}")

# ¿Cómo demonios evitamos que la función haga 200 Millones de llamadas duplicadas inútiles pidiéndose lo mismo a las demás? 
# La solución secreta de la industria, la veremos en el Nivel 4 (Caché Memoization).
