# 03_generador_infinito.py
# Nivel 3: Bucles infinitos seguros
#
# Un 'return' normal no puede manejar un "while True" porque la computadora 
# se congelaría intentando crear una lista infinita.
# Con 'yield' es totalmente posible, ¡porque se procesa uno a la vez!

def contador_infinito(inicio=0):
    numero = inicio
    while True: # Bucle infinito
        yield numero
        numero += 1

# Creamos nuestro contador que arranca en 100
generador_infinito = contador_infinito(100)

print("Obteniendo los primeros 5 números de una secuencia que nunca termina:")

# Como el generador es infinito, nosotros en el código principal tenemos el control 
# de cuándo dejar de pedirle datos para evitar problemas.
for i in range(5):
    siguiente_valor = next(generador_infinito)
    print(f"Valor: {siguiente_valor}")
