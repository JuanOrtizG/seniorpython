# Nivel 1 (Junior): Funciones base y Scope (Alcance)
# Objetivo: Definir métodos reutilizables y entender dónde viven las variables.

# 'def' define la función. Todo lo indentado pertenece a ella.
def emitir_saludo_cordial(nombre_usuario):
    # Esta es una VARIABLE LOCAL. Solo existe mientras dure la función.
    # Fuera de aquí, Python no tiene idea de qué es 'mensaje_interno'.
    mensaje_interno = f"Hola estimad@ {nombre_usuario}, bienvenido al sistema base."
    return mensaje_interno

print("--- Inicializando llamadas funcionales ---")
# La función actúa como una fábrica. Le damos el insumo (juan), trabaja y nos devuelve el producto (retorno).
resultado_final = emitir_saludo_cordial("Juan")
print(f"Producto de la función: {resultado_final}")

print("\n--- Analizando Errores de Alcance (Scope) ---")
try:
    # Intentamos acceder a la variable protegida que está DENTRO de la función desde afuera de ella:
    print(mensaje_interno)
except NameError as error:
    print(f"La teoría es correcta, la variable 'mensaje_interno' NO existe afuera: => {error}")
