# Nivel 5 (Senior/Architect): Validación de Validez del Árbol BST (¿Es Genuino?)
# Objetivo: Resolver el problema #98 de LeetCode ("Validate Binary Search Tree") destrozando el algoritmo DFS.

class NodoVal:
    def __init__(self, k): self.k=k; self.izq=None; self.der=None

# Problema clásico Famoso Nivel Arquitecto: 
# Alguien te pasa una variable memoria "Raiz", y jura e implora que es un Arbol Binario Perfecto (Menor a I, Mayor a D).
# Tú, como buen auditor, debes programar un algoritmo en O(N) que escanee su inframundo y avale True / False.

def auditoria_validar_bst(raiz) -> bool:
    """Implementación de Búsqueda por Profundidad Estricta (DFS) llevando Límites al Infinito."""
    
    # La magia: El nodo no solo debe ser mayor al padre directo arriba. A medida que avanza y baja, DEBE 
    # de ser mayor que absolutamente todos sus ascendientes pasados combinados de ese lado para mantener integridad.
    # Por ende, delegamos 2 variables "Limites de Muros Abiertos" con (-Infinito  |  +Infinito)
    def es_valido_el_frente_dfs(nodo_foco, rango_inferior, rango_superior):
        # Un nodo blanco, es nulo, siempre es validante en su soledad
        if not nodo_foco: 
            return True
            
        # [ALERTA DE SEGURIDAD CONTRACTUAL - FRACTURA EN MATRIZ]
        # El nodo rompió y sobresalió de sus "Cerramientos Máximos de Frontera Lógica".
        if not (rango_inferior < nodo_foco.k < rango_superior):
            return False
            
        # Expansión Binaria Múltiple: Dispara el Auditor hacia el foso Izquierdo (Muros Izquierdos), \
        # y al mismo segundo tiempo, lo dispara hacia al foso Derecho para un doble cruce logístico.
        es_izq_segura = es_valido_el_frente_dfs(nodo_foco.izq, rango_inferior, nodo_foco.k) # El techo de la IZQ se comprime para valer ahora esta Raíz Local
        es_der_segura = es_valido_el_frente_dfs(nodo_foco.der, nodo_foco.k, rango_superior) # El suelo de la DER se estrecha
        
        return es_izq_segura and es_der_segura
        
    return es_valido_el_frente_dfs(raiz, float('-inf'), float('inf'))

# --- Simulaciones ---

# Árbol Falso e Impostor:
#      5
#     / \
#    1   4    <-- !! ERROR LETAL !! El '4' está la ramificación "Mayor o Derecha" del 5. Al ser menor, violó 100% las Leyes de Física BST!.
arbol_invalido = NodoVal(5); 
arbol_invalido.izq = NodoVal(1); 
arbol_invalido.der = NodoVal(4)

print("--- Auditoría DFS Iniciada ---")
print(f"¿Paso exitoso el arbol Nro 1?: {auditoria_validar_bst(arbol_invalido)}")


# Árbol Limpio (El mismo diagrama resuelto):
#      5
#     / \
#    1   8
arbol_genuino = NodoVal(5); 
arbol_genuino.izq = NodoVal(1); 
arbol_genuino.der = NodoVal(8)
print(f"¿Paso exitoso el arbol Nro 2?: {auditoria_validar_bst(arbol_genuino)}")
