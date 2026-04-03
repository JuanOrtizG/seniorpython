# Nivel 4: Anotaciones de Tipo Avanzadas (Unions, Optionals, Callables y Any)
# Objetivo: Utilizar anotaciones avanzadas para tipar parámetros y retornos flexibles sin sacrificar la seguridad de las herramientas de análisis estático.

from typing import Union, Optional, Callable, Any

print("--- 1. Múltiples Posibilidades Restringidas (Union o el operador '|' en Python 3.10+) ---")
# En el desarrollo real, existen funciones diseñadas correctamente para procesar más de un tipo de dato.
# Por ejemplo, una función matemática puede aceptar tanto números enteros (int) como decimales (float).
# Para definir explícitamente esta flexibilidad restrictiva, empleamos `Union`:
def descontar_impuestos(valor_neto: Union[int, float]) -> float:
    return float(valor_neto) * 0.81


print("\n--- 2. Manejo de Valores Ausentes o Nulos (Optional) ---")
# Al interactuar con bases de datos o servicios externos, a menudo un registro es probable que no exista.
# Si la función devuelve un `None` sin haberlo avisado en el tipado, herramientas como Mypy y el IDE nos alertarán de malas prácticas.
# Nota importante: `Optional[str]` es exactamente un atajo sintáctico más legible de escribir `Union[str, None]`.
def buscar_candidato_en_bd(cedula_id: int) -> Optional[str]:
    if cedula_id == 500:
        return "Candidato Encontrado (String)"
    return None # Válido e inocuo gracias a la protección del tipado Optional.


print("\n--- 3. Funciones pasadas como parámetros y Callbacks (Callable) ---")
# Al crear funciones avanzadas o decoradores, suele pasarse funciones enteras por parámetro.
# Necesitamos tiparlas estrictamente.
# La Sintaxis para declarar una aserción de esto es: Callable[[Tipos_Parametros_Entrada], Tipo_Retornado]
def ejecutar_funcion_inyectada(funcion_interna: Callable[[int, int], int]) -> int:
     print(">> Ejecutando función interna (Callable)...")
     # Ejecutando la función pasada como argumento
     return funcion_interna(100, 50)


print("\n--- 4. Escape del Análisis Estricto (Any) ---")
# `Any` significa literalmente "Cualquier Tipo". 
# Marcar algo como `Any` es indicarles al IDE (Mypy) o linter que "apague" la verificación estricta de ese objeto o variable.
# ESTÁ TOTALMENTE DESACONSEJADO en el entorno empresarial debido a que su uso indiscriminado quita el propósito de las Type Annotations.
# Su uso legítimo se limita a la migración paulatina de proyectos enormes antiguos (Legacy) o al lidiar con librerías externas que carecen de tipos fijos.
dato_dinamico: Any = []
dato_dinamico = 405  # Cambiamos libremente de una Lista a un Entero sin recibir alertas estáticas protectivas.
