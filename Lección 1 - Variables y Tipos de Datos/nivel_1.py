# Nivel 1 (Junior): Creación estándar de primitivos
# Objetivo: Asignar valores correctamente sin declarar el tipo.

# Los nombres de variables en Python (snake_case) deben ser descriptivos.
nombre_usuario = "Juan Perez" # Tipo de dato texto: String (str)
edad_actual = 28            # Tipo de dato Entero: Integer (int)
estatura_metros = 1.76      # Tipo de dato Decimal: Float (float)
es_estudiante = True        # Tipo de dato Booleano: Boolean (bool) - Ojo, empieza con mayúscula

# Podemos descubrir qué tipo de dato le asignó Python internamente a cada variable
# usando la función nativa 'type()'.
print("Variable 'nombre_usuario':", nombre_usuario, "| Tipo:", type(nombre_usuario))
print("Variable 'edad_actual':", edad_actual, "| Tipo:", type(edad_actual))
print("Variable 'estatura_metros':", estatura_metros, "| Tipo:", type(estatura_metros))
print("Variable 'es_estudiante':", es_estudiante, "| Tipo:", type(es_estudiante))


