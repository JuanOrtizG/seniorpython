# Nivel 2 (Junior): Construyendo la Caja Individual (El Nodo)
# Objetivo: Diseñar la pieza microscópica que forma las Linked Lists a mano.

# Toda Linked List comienza creando un "Nodo".
# Imagina un Nodo como un vagón de tren que tiene dos compartimientos: 
# 1) Carga en sí misma (Tu dato útil).
# 2) Un gancho o GPS magnético (Pointer) que señala hacia el siguiente Vagón. 
# Nada más.

class Nodo:
    """Clase fundamental para estructuras de datos dinámicas en memoria no-contigua."""
    def __init__(self, datos):
        self.datos = datos     # Aquí va el payload (El número, string, o archivo)
        self.siguiente = None  # Al nacer, el vagón asume que aún no tiene a nadie enganchado atrás, por eso apunta a "None"

print("--- Constructor de Nodos ---")

# Creamos Tres Nodos huérfanos viviendo solos y flotando muy ajenos entre sí en la RAM global.
nodo_alfa = Nodo("Carga_A")
nodo_beta = Nodo("Carga_B")
nodo_gamma = Nodo("Carga_C")

print(f"Vagón aislado 1 posee: {nodo_alfa.datos} y apunta a -> {nodo_alfa.siguiente}")

print("\n--- Conectivos (Enganchando los Vagones) ---")
# Ahora los encadenamos asignando el GPS de un vagón apuntando, hacia ¡la identidad física del siguiente vagón!
# ¡ACABAMOS DE CREAR ENLAZADO!
nodo_alfa.siguiente = nodo_beta
nodo_beta.siguiente = nodo_gamma

# ¿Qué magia logramos? Desde el primer Nodo, podemos viajar infinitamente leyendo la carga del tercero sin conocer
# remotamente la variable "nodo_gamma", simplemente "caminando" por sus cordones umbilicales:
print(f"Yo tengo a alfa, le pregunto a alfa a quién tiene él, y a ese, qué carga trae: {nodo_alfa.siguiente.siguiente.datos}")
