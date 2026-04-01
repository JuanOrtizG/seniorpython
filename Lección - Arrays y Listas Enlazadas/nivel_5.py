# Nivel 5 (Senior/Architect): Eliminación en el Medio y Punteros Perdidos
# Objetivo: Romper un Nodo de la mitad re-cosiendo la memoria puenteándolo por los lados.

# Si en un Array borras al del medio, todos los que estaban atrás se caen y Python gasta CPU en "Correrlos un paso".
# En una LinkedList, si eliminamos B dentro de A-B-C, simplemente tomamos el GPS de A, y lo reconectamos directamente hacia C. B morirá solo.

class Nodo:
    def __init__(self, v): self.v = v; self.s = None

class MasterLinkedList:
    def __init__(self): self.head = None
    
    def inyectar(self, v):
        # Insert al Final
        n = Nodo(v)
        if not self.head:
            self.head = n
            return
        curr = self.head
        while curr.s: curr = curr.s
        curr.s = n

    def eliminar_objetivo(self, valor_aborrar):
        print(f"\n[COMANDO] => Iniciando purga del eslabón: '{valor_aborrar}'...")
        curr = self.head
        
        # Caso Bordes (Edge Case Especial): ¿Qué pasa si la misma CABEZA CORONADA tiene el valor?
        if curr is not None and curr.v == valor_aborrar:
            self.head = curr.s # Movemos la corona al siguiente y desterramos a la vieja.
            return True
            
        # Caso Medio Frecuente: Caminantes en Búsqueda
        previo = None # Este acompañante lo seguira por detras... como su sombra
        
        # Repite hasta la muerte o hasta encontrar al Objetivo
        while curr is not None and curr.v != valor_aborrar:
            previo = curr # El sombra ocupa el lugar de la persona actual
            curr = curr.s # La persona avanza 1 paso
            
        # Rompió el bucle por dos motivos: Llegamos al abismo Null o topamos con el objetivo.
        if curr is None:
            # Era el abismo (El objetivo no existía en el universo entero)
            return False 
            
        # ¡LO TENGO ACORRALADO!
        # Curr está parado sobre la Víctima (El Nodo a destruir).
        # Previo está parado en el Nodo que vive Inmediatamente anterior.
        # Proceder con la desconexión Quirúrgica (Garbage Collection Death):
        
        print(f"[COMANDO] => Reconectando el puntero del Anterior ('{previo.v}') directamente hacia el posterior.")
        # El puntero del 'Anterior' se volará por el cielo brincando a 'Víctima' y apuntará largo hacia el hermano de 'Victima'.
        previo.s = curr.s
        # ¡PUM! Sin puentes desde la Izquierda que apunten a Curr (Victima), Curr queda flotando en el olvido, 
        # huérfano para siempre en la inmensidad de la RAM de Python, y eventualmente el CPU 
        # (El Garbage Collector Nativo) barrerá y erradicará el bloque sin que tú debas preocuparte `O(1)`.
        return True

    def visualizar(self):
         c=self.head; route=[]
         while c:
             route.append(str(c.v)); c = c.s
         print(" :: ".join(route))

# Test
cadena = MasterLinkedList()
cadena.inyectar("Alfa")
cadena.inyectar("Beta")
cadena.inyectar("Gamma")
cadena.inyectar("Delta")

print("--- Estructura Original Intacta ---")
cadena.visualizar()

# Borrado del Medio (Fuego)
cadena.eliminar_objetivo("Gamma")
cadena.visualizar()
