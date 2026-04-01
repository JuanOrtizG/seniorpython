# Nivel 4 (Advanced): Ambigüedades Fijas Profesionales (Unions, Optionals, Callables)
# Objetivo: Tipar funciones supremas variables sin recaer en la Degeneración Asquerosa del Duck typing usando Uniones Oficiales de la Matriz.

from typing import Union, Optional, Callable, Any

print("--- 1. El Cruce Dimensional (UNION O ' | ') ---")
# ¿Qué pasa si una función está diseñada con amor infinito para que procese EXCELENTEMENTE BIEN a Números ENTEROS [10] Pero también a DECIMALES [10.5]?
# Usamos UNION lógico matemático!
def descontar_inmanente_impuesto(valor_neto: Union[int, float]) -> float:
    return float(valor_neto) * 0.81


print("\n--- 2. El Agujero Negro Existencial de Bases de Datos nulas (OPTIONAL) ---")
# ¿Has buscado a un usuario en la Base de Datos... Y no existe porque lo borraron?
# Devuelve `None`. Si no habías tipado que `PODÍA DEVOLVER UN 'NONE'`, el tipado explota asilado!
# Ojo: Optional[str] es EXACTAMENTE una máscara hermosa disfrazando esto: Union[str, None].
def buscar_candidato_en_mysql_bd(cedula_id: int) -> Optional[str]:
    if cedula_id == 500:
        return "Candidato_Estrella_Encontrado_Str_Vivo"
    return None # Lícito, Válido, Legal en Tipos.


print("\n--- 3. El Meta-Tipado Involutivo Insumiso de Callables (FUNCIONES INYECTADAS) ---")
# ¿Recuerdas Decoradores Niveles Atras? ¿Ese `def deco(func)` asquerosamente Ciego?
# ¡AQUÍ TIPAMOS Y BLINDAMOS QUE EL ARGUMENTO SEA OBLIGATORIAMENTE UN OBJETO VIVO FUNCIÓN!
# Sintaxis Falsa: Callable[[ArgumentosInputsO_Vacios], RetornoDeEsaFuncionAislada]
def inyector_magico_traga_func(   funcion_esclava: Callable[[int, int], int]  ) -> int:
     print(">> Evaluando Logaritmicamente Función Esclava Callable..")
     # Ejecutando
     return funcion_esclava(100, 50)


print("\n--- 4. La Capitulación Abominable Asquerosa Rota (ANY) ---")
# Any es la rendición. Es decirle a MyPy Linter: "Odio programar... apaga tu seguridad Mítica en VS y ríndete aceptando lo que yo te meta, Pato Typing Asqueroso".
# PROHIBIDO EL USO DE ANY EN GRANDES LIGAS. 
basura_universal_degenerada: Any = []
basura_universal_degenerada = 405  
