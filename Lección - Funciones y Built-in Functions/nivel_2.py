# Nivel 2 (Junior): *args, **kwargs y Parámetros por Defecto
# Objetivo: Crear funciones flexibles que puedan ingerir una cantidad infinita de datos.

# "rol='invitado'" es un Valor por Defecto. Si el que llama la función
# no especifica un rol, la función automáticamente toma el bastón y pone 'invitado'.
def construir_perfil(nombre, rol="invitado"):
    print(f"Usuario: {nombre} | Ocupa el cargo de: {rol}")

# *args: "Argumentos Posicionales Infinitos"
# Python absorbe todo lo que le mandes sin nombre, y lo empaca en una Tupla automática.
def motor_de_suma_masiva(*args):
    """Suma absolutamente todos los números que le envíes."""
    print(f"Números recibidos empaquetados como tupla: {args}")
    return sum(args) # 'sum()' es una Build-in Function

# **kwargs: "Keyword Arguments"
# Python absorbe todo lo que le mandes NOMBRADO, y lo empaca en un Diccionario.
def ficha_medica(**kwargs):
    print(f"Ficha creada: {kwargs}")

print("--- 1. Parámetros Nominales ---")
# Solo mandamos el nombre, el rol lo asume por defecto.
construir_perfil("Marta_22")
# Y acá sobreescribimos el valor por defecto:
construir_perfil("Carlos", rol="admin")

print("\n--- 2. Absorción Inmensa *args ---")
total_sumado = motor_de_suma_masiva(10, 5, 20, 100, 2)
print("Suma procesada:", total_sumado)

print("\n--- 3. Absorción Diccionaria **kwargs ---")
ficha_medica(paciente="Roberto", fiebre=True, temperatura_actual=39.5)
