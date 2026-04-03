# Nivel 4 (Advanced): Travesía "In-Order" (Listado Ordenado Automático)
# Objetivo: Realizar la caminata técnica más requerida en las entrevistas del GAFA (Google, Apple, Facebook, Amazon).

class N:
    def __init__(self, key): self.key=key; self.l=None; self.r=None
def _i(r, k):
    if not r: return N(k)
    if k < r.key: r.l = _i(r.l, k)
    elif k > r.key: r.r = _i(r.r, k)
    return r

arbol_caotico = None
# Insertamos un remanente caótico de números totalmente fuera de sintonía en un Árbol desde Acero.
insumos = [7, 20, 5, 15, 10, 4, 33, 2, 25, 6]
for n in insumos:
    arbol_caotico = _i(arbol_caotico, n)

# --- LA TRAVESÍA SECRETA "IN-ORDER" --- 
# Un BST tiene una característica arquitectónica celestial: 
# Si caminas su estructura de nodo a nodo siguiendo el orden estricto de [Izquierda -> Imprimir Al Centro -> Derecha], 
# ¡Los números extraídos florecerán Perfectamente Ordenados al 100% de menor a mayor automágicamente! (Sin usar 'sort').

def recorrer_y_extraer_orden_celestial(raiz):
    if raiz is not None:
        # Fase 1: Excavamos, sumergimos y empujamos la consciencia total todo el abismo hacia la profunda IZQUIERDA.
        recorrer_y_extraer_orden_celestial(raiz.l)
        
        # Fase 2: Al rebotar y emerger a un Centro de vuelta (In-Order), ¡Recolectamos e inyectamos a la salida!.
        print(raiz.key, end=" -> ")
        
        # Fase 3: Por puro formalismo, al vaciar el Centro, caemos e invadimos al hermano DERECHO si es que lo hay.
        recorrer_y_extraer_orden_celestial(raiz.r)


print(f"Lista Sucia de Ingesta: {insumos}")

print("\n--- Extracción Masiva (In-Order Traversal) ---")
# Imprimirá un flujo de salida continuo perfectamente de menor a mayor sin gastar procesos en C.
recorrer_y_extraer_orden_celestial(arbol_caotico)
print("FIN")
