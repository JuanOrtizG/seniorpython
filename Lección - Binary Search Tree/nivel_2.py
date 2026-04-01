# Nivel 2 (Junior): Construyendo el Inyector Recursivo de Valores
# Objetivo: Forzar al programa a respetar las reglas matemáticas (Menor_Izq, Mayor_Der) sin nuestra intervención.

class NodoPuro:
    def __init__(self, e): self.e = e; self.izq = None; self.der = None

def insertar_al_arbol(raiz: NodoPuro, valor_inesperado: int) -> NodoPuro:
    """Función de Auto-Ruteo Mágico O(log N) que ubica un elemento donde amerite."""
    
    # Caso Base Crítico 1: ¡Llegamos a mar abierto (None)! 
    # Plantamos bandera, materializando la variable inyectada a la realidad molecular.
    if raiz is None:
        return NodoPuro(valor_inesperado)

    # Caso Regla de Oro "A": El intruso es estricta o cruelmente Menor que nuestro Tallo actual.
    if valor_inesperado < raiz.e:
        # Aquí se devela la recursión brutal. Le ordenamos seguir escabando Hacia Las Sombras Izquierdas.
        # Todo lo que escupa desde allá y devuelva, lo anclamos fuertemente a nuestra rienda `.izq`.
        raiz.izq = insertar_al_arbol(raiz.izq, valor_inesperado)
        
    # Caso Regla de Oro "B": El intruso es estricta o cruelmente Mayor al Tallo local de esta fracción de vida.
    elif valor_inesperado > raiz.e:
        # Se hunde hacia las oscuras fosas ramificadoras del lado derecho sinfín.
        raiz.der = insertar_al_arbol(raiz.der, valor_inesperado)

    # El retorno unificante y devuelto siempre nos lleva a devolver exactamente La Raíz Actual ya actualizada de abajo para arriba a los de arriba.
    return raiz

print("--- Sembrando un Árbol Binario Algorítmico ---")

# Nota como en este sistema, la inserción NUNCA da error, solo se escabulle hasta chocar con pared
tronco_global = NodoPuro(50)  # Valor Base Fijo
insertar_al_arbol(tronco_global, 30)
insertar_al_arbol(tronco_global, 70)

# Un 20 debe irse a la < Izquierda del 50... para luego chocar con 30 y volver a irse a la Izquierda < del 30!
insertar_al_arbol(tronco_global, 20)
# Un 45 debe irse a la < Izquierda del 50... luego chocar con 30 e irse a la DERECHA > del 30!
insertar_al_arbol(tronco_global, 45)

print("\n--- Navegación a Ciegas para el Comprobamiento Interno ---")
print(f"Centro Raíz Absoluta: {tronco_global.e}")
print(f"Hijo Izquierdo del Centro: {tronco_global.izq.e}")
print(f"Sub-Hijo Derecho que salió colgado de la Rama Izquierda (Nivel -2 Profundidad): {tronco_global.izq.der.e} (Debe ser el 45)")
