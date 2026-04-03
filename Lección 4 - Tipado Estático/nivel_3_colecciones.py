# Nivel 3: Tipado de Colecciones 
# Objetivo: Añadir anotaciones de tipo a estructuras de datos compuestas (como Listas, Diccionarios y Tuplas) para asegurar que su contenido sea predecible.

# Importación del módulo typing (muy utilizado en versiones de Python pre-3.9 para anotar colecciones):
from typing import List, Dict, Tuple, Set

# En Python básico, es perfectamente válido crear una colección con tipos de datos mezclados:
lista_mixta_sin_tipar = [1, "hola", 3.4, {"clave": "valor"}] # Esto es válido dinámicamente, pero puede dificultar el mantenimiento si en el futuro se itera asumiendo que solo hay números.

print("--- 1. Colecciones Homogéneas (List y Set) ---")

# Declaramos que esta lista va a contener exclusivamente elementos de tipo String (cadena de texto).
nombres_familia: List[str] = ["Maria", "Pedro", "Arturo"] 
# Nota: A partir de Python 3.9+, se recomienda usar la colección nativa estandarizada minúscula: `list[str]`

# Declaramos un Set (conjunto sin duplicados) en el cual solo podemos insertar números enteros (Integer).
ids_empleados_set: Set[int] = {1001, 1002, 1003}

print("Lista de Strings (List): ", nombres_familia)


print("\n--- 2. Tipado Estructurado en Diccionarios (Dict) ---")
# El tipado de diccionarios requiere especificar 2 valores: [TipoDeLaClave, TipoDelValor].
# Aquí declaramos que las llaves (keys) siempre serán String, y los valores internos (values) siempre Integer:
edades_empleados: Dict[str, int] = {
     "juan_perez": 30,
     "alfa_tester": 45,
     "dev_ops_sr": 28
}
# Descomentar el siguiente código arrojaría una sugerencia de error formal en tu IDE (IntelliSense) o al analizar el código con Mypy:
#edades_empleados["nuevo_empleado"] = "Veinte"


print("\n--- 3. Tuplas de Tamaño Fijo (Tuple) ---")
# Una coordenada satelital GPS convencional generalmente requiere exactamente dos mediciones decimales estructuradas.
# Al usar Tuple especificamos explícitamente ambos índices esperados: una tupla conformada por dos tipos Float.
coordenada_gps: Tuple[float, float] = (-75.40552, 4.3001)

print("Coordenada Tupla Strict Tipada (Tuple):", coordenada_gps)

# Dominar el tipado estático de colecciones facilita escalar microservicios y refactorizar bases de código empresariales de una manera segura y legible.
