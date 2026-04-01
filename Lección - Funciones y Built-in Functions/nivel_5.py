# Nivel 5 (Senior/Architect): Closures y Fábricas de Funciones
# Objetivo: Usar memoria envuelta (Closures) sentar bases para los Decoradores en Módulos de OOP.

def creador_de_multiplicadores(factor: int):
    """
    Esto es una FÁBRICA DE FUNCIONES.
    Recibe un factor y construye/retorna una sub-función configurada permanentemente.
    """
    
    # Esta función subyacente NUNCA se ejecuta todavía. Solo se moldea.
    def multiplicador_interno(numero: int) -> int:
        # Aquí ocurre la "Closure" o "Clausura": La subfunción RECUPERA y "atrapa" 
        # para siempre la variable 'factor' de su función Padre, incluso después 
        # de que la función Padre terminara y muriera en la RAM.
        return numero * factor
    
    # Aquí estamos DEVOLVIENDO LA FUNCIÓN en forma física, no su resultado
    return multiplicador_interno


print("--- Closures Arquitectónicos ---")

# Al llamar al padre, no nos da un número. Nos da un arma forjada.
# Generamos dos funciones hijas distintas totalmente configurables en la fábrica:
arma_duplicadora = creador_de_multiplicadores(2)
arma_triplicadora = creador_de_multiplicadores(3)

print("Tipo de Objeto Fabril:", type(arma_duplicadora)) 
# Salida: <class 'function'>

# Ahora, a fuego vivo, utilizamos nuestras armas en el código:
valor = 10
print(f"El {valor} pasado por el Duplicador resulta: {arma_duplicadora(valor)}")
print(f"El {valor} pasado por el Triplicador resulta: {arma_triplicadora(valor)}")

# 🎯 RETO:
# Lo que acabas de ver es el motor absoluto detrás del Nivel 3 (Decoradores Mágicos) de Python.
# Si tuviéramos una función fábrica que reciba a otra función `def fabricar(funcion_externa):`, estarías
# creando un Decorador (los que usan el símbolo @arroba). 
