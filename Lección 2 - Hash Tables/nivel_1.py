# Nivel 1 (Junior): El Uso Nativo del Hash (Diccionarios Básicos)
# Objetivo: Instanciar y aprovechar la Hash Table precompilada del lenguaje CPython.

# En Python, si usas llaves `{}` y depositas valores con una Clave 'Key: Value',
# estás usando bajo demanda una Hash Table perfecta de altísimo rendimiento.
tabla_hash_usuarios = {
    "empleado-x1": "Juan Rodriguez", # La clave (A la izquierda) será procesada Matemáticamente (Hasheada)
    "super-admin": "Maria Antonieta",
    "bot-watcher": None
}

print("--- Velocidad Divina de Lookup O(1) ---")
# Esto funciona tan exageradamente rápido (casi milisegundo cero), porque
# Python no lee ni compara strings ni indexaciones de longitud. 
# Toma el string "super-admin", saca su número fantasma subyacente y aparece ahí.
nombre_admin = tabla_hash_usuarios["super-admin"]
print(f"Resultado del Lookup instantáneo: {nombre_admin}")


print("\n--- Inserción / Mutación al Vuelo ---")
# Si el objeto no existe, es computacionalmente mapeado e inoculado en base al nuevo Hash
tabla_hash_usuarios["empleado-x50"] = "Pedro Pascal"
print("Tabla Actualizada en O(1) al Vuelo:")
print(tabla_hash_usuarios)

# ⚠️ Pero cuidado. 
# Esto lanzará KeyError crítico si le preguntas por algo que en su vida escuchó,
# porque si la función Hash tira el número 900, y resulta que 900 esta vacío de fábrica, levanta fuego.
# Descomentar generará el crasheo:
# print(tabla_hash_usuarios["invitado-x1"]) 
