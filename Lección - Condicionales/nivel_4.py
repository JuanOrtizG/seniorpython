# Nivel 4 (Advanced): Cortocircuitos y Operadores Ternarios
# Objetivo: Asignaciones condicionales matemáticas destiladas a una sola línea y evaluación perezosa.

print("--- 1. Operador Ternario (Línea Única Expréss) ---")
# Sintaxis: [Lo que quieres asignar si es Verdad] if [La Condición] else [Lo que quieres asignar si es Falso]
rol = "supervisor"

# En otros lenguajes tendrías que abrir un bloque if/else largo ocupando 4 a 5 líneas solo para guardar esta variable.
asignador_privilegios = True if rol == "supervisor" else False
print(f"¿Los privilegios han sido volcados?: {asignador_privilegios}")


print("\n--- 2. Efecto Cortocircuito (Caché por Defecto) ---")
# Cuando validas con un 'or', Python deja de leer instantáneamente cuando intercepta el primer elemento Verdadero.
# Esto se convirtió en un hack oficial en la industria para "Asignar Valores por Defecto" rápidos.

input_cliente = "" # El motor detecta esto como un enorme False

# Como 'input_cliente' es Falso, el operador 'or' pasa a la siguiente lectura en la cadena y ve que
# el string literario tiene contenido, por ende, es Verdadero. La búsqueda se detiene y es lo que se incrusta.
nickname_final = input_cliente or "Usuario Misterioso_404"
print(f"Bienvenido a la sala de chat, {nickname_final}")
