# Nivel 4 (Advanced): Type Hints y Contexto de Ejecución (__name__)
# Objetivo: Aprender sobre "Type Hints" (Tipado estático opcional) y aislar ejecución.

# Añadimos Type Hints: ': str' y '-> str'. 
# Esto no evita errores directamente como en Java, pero ayuda al editor
# a autocompletar y detectar problemas de tipos si usamos herramientas como 'mypy'.
def formatear_nombre_usuario(nombre_sucio: str) -> str:
    """Limpia espacios en blanco y pone la primera letra en mayúscula."""
    # Las cadenas son objetos y tienen métodos útiles encadenables.
    nombre_limpio = nombre_sucio.strip().capitalize()
    return nombre_limpio

# --- Best Practice Crucial ---
# '__name__' es una variable mágica que Python crea automáticamente.
# Si ejecutamos este archivo directamente en la consola (Ej: python nivel_4.py),
# '__name__' valdrá '__main__'.
# Pero si IMPORTAMOS este archivo desde otro lugar, NO SE EJECUTARÁ el bloque inferior.
if __name__ == "__main__":
    usuario = "  juan perez  "
    print(f"Original: '{usuario}'")
    
    resultado = formatear_nombre_usuario(usuario)
    print(f"Formateado (Prod Ready): '{resultado}'")
