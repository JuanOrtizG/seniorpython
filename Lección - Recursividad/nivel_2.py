# Nivel 2 (Junior): Factorial Matemático Inverso
# Objetivo: El ejemplo académico clásico usando 'Salto de Retorno de Variables'.

# Matemática: Factorial de 5! quiere dictar -> 5 * 4 * 3 * 2 * 1 = 120

def calcular_factorial(n: int) -> int:
    # Caso de Base y Parada forzosa en seco.
    # El factorial de 1 (y de 0) es 1. Ahí el algoritmo toca un muro inquebrantable limitante en el fondo.
    if n <= 1:
        return 1
        
    # Salto de Fe (Returns Empotrados):
    # Imagínatelo como si al llamar a 'n-1', estuvieras pausando tú propio bloque 
    # dejando este cálculo a la mitad en estado de "congelamiento" del CallStack, hasta que el Clon 
    # por debajo de ti termine su tarea y te envíe mediante un ascensor tu número hacia arriba para poder multiplicar.
    return n * calcular_factorial(n - 1)

numero_deseado = 5
resultado = calcular_factorial(numero_deseado)

print(f"El procesamiento estricto recursivo del Factorial {numero_deseado}! derivó la suma abismal en: {resultado}")
