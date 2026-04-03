# Nivel 3 (Semiconsiderado): Implementando la Búsqueda Mítica O(log N)
# Objetivo: Diseñar el logaritmo binario ultra sónico para interceptar elementos acortando distancias siderales.

class N:
    def __init__(self, key): self.key=key; self.l=None; self.r=None

# Inicializamos y blindamos nuestro Arbol de Test masivo estático.
tree_root = N(100)
tree_root.l = N(50)
tree_root.r = N(200)
tree_root.l.l = N(25)
tree_root.l.r = N(75)

def busqueda_binary_tree(raiz: N, objetivo_letal: int) -> bool:
    """Busca y destroza cortando ramas masivas para encontrar el dictamen."""
    
    # Condición Crítica Mortífera de Finalización #1 - "Tope de abismo sin éxito".
    # Caímos en mar ciego, dictaminamos que la entidad no existe en los billones de líneas del Array. Falso.
    if raiz is None:
        return False
        
    # Condición de Finalización #2 - "Asesinato Lógico".
    # Encontramos brutalmente de cara el elemento en este mismo cruce. ¡CORONA DE PUNTOS!
    if raiz.key == objetivo_letal:
        return True
        
    # SI NINGUNA COINCIDIÓ (Bifurcaciones Destructivas)
    if objetivo_letal < raiz.key:
        # El misil objetivo debe hallarse forzadamente hacia la izquierda (Por reglas matemáticas divinas)
        # Por ende, llamo a re-lanzar la búsqueda EXCLUSIVAMENTE mandando las tropas a la rama Izquierda.
        # Descartando a sangre fría toda latencia generada por la inmensamente grande y compleja rama de los Millones de datos de la Derecha.
        print(f"[Algoritmo Intersección]: Descartando Derecha de '{raiz.key}' (Es mayor al Objetivo). Moviendo a la Izquierda.")
        return busqueda_binary_tree(raiz.l, objetivo_letal)
        
    else:
        # Mismo paso reverso
        print(f"[Algoritmo Intersección]: Descartando gigantesca Izquierda de '{raiz.key}'. Redirigiendo Fuerzas Derecha.")
        return busqueda_binary_tree(raiz.r, objetivo_letal)


print("--- Ensayo Quirúrgico (Operando Búsqueda [75]) ---")
# ¿Cuántos saltos en milésimas gasta en buscar '75'?
resultado = busqueda_binary_tree(tree_root, 75)
print(f"=> Estado Operacional: ¿Hallado con Precisión?: {resultado}\n")

print("--- Ensayo Crítico Fantasma (Buscando [99]) ---")
busqueda_binary_tree(tree_root, 99)
