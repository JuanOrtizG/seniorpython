# Nivel 3 (Semiconsiderado): Implementando el Gestor (La LinkedList Class)
# Objetivo: Encapsular el desastre de los Nodos interconectados bajo un gestor central.

class Nodo:
    def __init__(self, datos):
        self.datos = datos
        self.siguiente = None

class ListaEnlazada:
    """Administrador absoluto. Encargado de llevar cuenta de quién es el vagón Cabecera."""
    def __init__(self):
        self.cabeza = None # El 'Head'. Si sabemos quién es el primero, lo sabemos todo.
    
    def insertar_al_final(self, nuevo_dato):
        """Camina hasta el abismo final del túnel y cuelga ahí el nuevo Nodo."""
        nodo_fresco = Nodo(nuevo_dato)
        
        # Caso Especial: ¿Y si la lista estaba completamente vacía antes?
        if self.cabeza is None:
            self.cabeza = nodo_fresco # Te bautizo como el Vagón Uno.
            return
            
        # Flujo Normal: Tenemos que viajar caminado desde el primero hasta el que NO tenga nadie por delante suyo (siguiente = None).
        vagon_actual = self.cabeza
        while vagon_actual.siguiente is not None:
             # Así "caminamos": Cambiando nuestra perspectiva al siguiente coche.
             vagon_actual = vagon_actual.siguiente
             
        # Una vez se interrumpe el While, significa que llegamos al último vagón.
        # ¡Magia! Le decimos a ese último vagón que su siguiente es nuestro nuevo nodo fresco.
        vagon_actual.siguiente = nodo_fresco

    def imprimir_recorrido(self):
        """Utilidad táctica visual para entender a quién mira quién."""
        actual = self.cabeza
        recorrido = ""
        while actual is not None:
            recorrido += f"[{actual.datos}] -> "
            actual = actual.siguiente
        recorrido += "Null (Final)"
        print(recorrido)

if __name__ == "__main__":
    lista_inteligente = ListaEnlazada()
    
    # Enganchándolos al abismo por el gestor de clase...
    lista_inteligente.insertar_al_final("Génesis")
    lista_inteligente.insertar_al_final("Beta")
    lista_inteligente.insertar_al_final("Omega")
    
    print("Arquitectura Subyacente generada en memoria:")
    lista_inteligente.imprimir_recorrido()
