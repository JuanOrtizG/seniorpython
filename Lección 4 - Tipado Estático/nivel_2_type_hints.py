# Nivel 2: Uso básico de Type Annotations (Sintaxis de Tipado)
# Objetivo: Reestructurar el cálculo salarial utilizando anotaciones de tipo (Type Hints) introducidas en Python 3.5.

# 1. Parámetros `nombre: tipo`: Se añade después del parámetro para indicar qué tipo de dato se espera recibir.
# 2. Retorno `-> tipo`: Se añade antes de los dos puntos finales `def ...() -> tipo:` para indicar el tipo de dato que la función devolverá.

def procesar_salario(descuento_salud: float, sueldo_bruto: int) -> float:
    """
    Resta el descuento de salud (float) al sueldo bruto (int).
    
    Gracias a las anotaciones de tipo, declaramos explícitamente que esperamos un float y un int como entrada,
    y documentamos que la salida de esta función siempre será de tipo float.
    """
    
    salario_neto: float = float(sueldo_bruto) - descuento_salud
    
    return salario_neto

# Beneficios INMEDIATOS en el entorno de desarrollo:
# Al utilizar editores como VSCode o PyCharm, si acercas el cursor o intentas invocar a esta función,
# el Editor/IntelliSense mostrará la firma completa con los tipos requeridos, sin necesidad de leer el código interno.

resultado_salario: float = procesar_salario(58.30, 2500)
print(f"Cálculo procesado correctamente con tipado estático: {resultado_salario}")

# Declaración de variables básicas con anotaciones explícitas:
moneda_elegida: str = "USD Dolares"
usuarios_empresa: int = 405

# ¿Qué pasa si enviamos un String (texto) a esta función a pesar de que pide un 'float' y un 'int'?
# procesar_salario("noventa", "mil")
# PYTHON AÚN ASÍ INTENTARÁ EJECUTAR ESTO HASTA FALLAR CON UN ERROR (RuntimeError). Esto se debe a que, como vimos, las anotaciones de tipo son ignoradas en tiempo de ejecución.
# => ¿Cómo obligamos a que se prevenga este error en etapas tempranas? Usaremos una herramienta de análisis estricto (linter/checker) llamada "Mypy" que conoceremos más adelante.
