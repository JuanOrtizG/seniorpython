# Nivel 4 (Advanced): La supremacía de la Inserción Frontal O(1)
# Objetivo: Destrozar a los Arrays Puros e insertar delante al instante sin impactar memoria colindante.

class Nodo:
    def __init__(self, valor):
        self.datos = valor
        self.siguiente = None

class FastLinkedList:
    def __init__(self):
        self.cabeza = None 
        
    def add_al_inicio_instantaneo(self, valor):
        """
        Operación O(1): Insertar de Primerito.
        Esto es por lo que las Listas Enlazadas dominan el Big Data front-insertion.
        """
        nuevo_nodo = Nodo(valor) # 1. Creamos la caja
        
        # 2. Obligamos al GPS de nuestra CAJA NUEVA a apuntar al que es la cabeza vieja de toda la línea de vida
        nuevo_nodo.siguiente = self.cabeza 
        
        # 3. Y le robamos la corona a la cabeza vieja, avisándole a la Lista 
        # Que de ahora en adelante, nuestra caja se corona como la Cabeza del tren.
        self.cabeza = nuevo_nodo
        # ¡Nadie se "empujó"!, no recorrimos ningún while (No caminamos el tren),
        # por esto, no importa si la lista pesa 1 mega byte o pesa 10.000 Tera Bytes,
        # insertar aquí le costará a tu Python exactamente el MISMO microsegundo cero `O(1)`. Magia.
        
    def imprimir_estado(self):
        ruta = []
        x = self.cabeza
        while x:
            ruta.append(x.datos)
            x = x.siguiente
        print(" -> ".join(ruta))

print("--- Simulador O(1) Big Data ---")
lista_rapida = FastLinkedList()

# Agregando siempre DE PRIMERAS instantaneamente (Push similar a Stacks)
lista_rapida.add_al_inicio_instantaneo("Cliente_1")
lista_rapida.add_al_inicio_instantaneo("Cliente_2")
lista_rapida.add_al_inicio_instantaneo("Cliente_3 VIP")

lista_rapida.imprimir_estado()
