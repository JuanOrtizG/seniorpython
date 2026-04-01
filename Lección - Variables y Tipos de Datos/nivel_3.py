# Nivel 3 (Semiconsiderado): Colecciones y PEP 8
# Objetivo: Organizar múltiples datos en colecciones estándar.

# 1. Lista (List): Ordenada y mutable (se pueden agregar/quitar cosas)
equipos = ["laptop", "mouse", "monitor"]
equipos.append("auriculares") # Modificando el contenido original (mutando)

# 2. Tupla (Tuple): Ordenada e inmutable (no cambia jamás, es más rápida y segura)
# Ideal para coordenadas, colores RGB, configuraciones que no deben borrarse por error.
config_pantalla = (1920, 1080)

# 3. Diccionario (Dict): Pares de 'Llave: Valor' para información estructurada
perfil_usuario = {
    "id": 404,
    "username": "codemaster_pro",
    "activo": True
}

# 4. Set: Colección desordenada sin duplicados (y ultra rápida para analizar si algo existe dentro)
ids_procesados = {101, 102, 103, 101} # El segundo '101' será ignorado automáticamente

print(f"Diccionario - Bienvenido usuario: {perfil_usuario['username']}")
print(f"Set (Observa cómo no repitió el 101): {ids_procesados}")
