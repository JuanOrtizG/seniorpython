# Nivel 1 (Junior): Entendiendo el Nodo Raíz Bilateral
# Objetivo: Extrapolar nuestro diagrama de Linked List al siguiente nivel, forjando Ramas dobles.

# A diferencia de nuestra Lista Enlazada Antigua, donde cada Nodo Solo apuntaba a 1 "siguiente",
# En la Arboleda Binaria obligatoriamente cada Nodo apunta al infinito a "2 destinos": Derecha o Izquierda.

class NodoArbol:
    def __init__(self, key):
        self.key = key             # La Huella Dactilar o Valor ID Absoluto (Ej: 50)
        self.izquierda = None      # La flecha o Puntero al hijo universal menor a él
        self.derecha = None        # La flecha o Puntero al hijo universal mayor a él

print("--- Inicializando Estructuras Cimientos ---")

# Plantamos el árbol clavando de forma maciza nuestra Semilla Raíz General
mega_raiz_central = NodoArbol(100)
print(f"Tallo principal coronado: {mega_raiz_central.key}")

# Creamos ramificaciones artificiales aisladas manuales
hijo_menor = NodoArbol(45)
hijo_mayor = NodoArbol(255)

# Amarramos, injertamos el entramado en memoria viva manualmente
mega_raiz_central.izquierda = hijo_menor
mega_raiz_central.derecha = hijo_mayor

print("\n--- Navegación y Observación Espacial ---")
print(f"Consultando qué resguarda el brazo Izquierdo de la Raíz Gral [100]: >> {mega_raiz_central.izquierda.key}")
print(f"Consultando el brazo Derecho: >> {mega_raiz_central.derecha.key}")
print(f"En cambio, si consultamos más allá del hijo Derecho, solo abisaremos el fin: {mega_raiz_central.derecha.derecha}")
