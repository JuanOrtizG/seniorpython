# Nivel 1 (Junior): El clásico e ineficiente Bubble Sort (Burbuja)
# Objetivo: Acomodar la lista obligando al número Mayor a "flotar" e ir empujándose como burbuja final hasta posicionarse en la cima a derechas.

def metodo_burbuja(matriz):
    longitud = len(matriz)
    
    # Bucle Mayor: Define la Cantidad Obligatoria de pasadas absolutas desde 0 (Ejemplo Pasará 5 Veces en rotación).
    for ciclo_pasada in range(longitud):
        
        # Bucle Fino de Combate Interno: Compara un vecino con su contiguo lado a lado
        # Usamos - ciclo_pasada - 1 porque sabemos estadísticamente que los "Burbujeados Mayores" 
        # del final YA se estacionaron con las vueltas y arreglos pasados, en la cima, fijos permanentemente.
        for index_actual in range(0, longitud - ciclo_pasada - 1):
            
            # ¡CONTRACCIÓN FATAL!
            # Si el tipo del cajón Tuyo es GIGANTESCO comparado a tu vecino DERECHO, lo aplastas y te intercambias!
            if matriz[index_actual] > matriz[index_actual + 1]:
                
                # Asignación de Intercambio Destructivo Mágico Pythonic: 
                # (No usamos variable .temp asquerozas, usamos tupla intercambiada in situ)
                matriz[index_actual], matriz[index_actual + 1] = matriz[index_actual + 1], matriz[index_actual]

# -----------------
insumo_caotico = [64, 34, 25, 12, 22, 11, 90]
print(f"Estado de la entropía salvaje inicial: {insumo_caotico}")

# Corremos la destructora (Como Bubble y casi todos alteran los valores físicamente con Swaps In-Situ, no hace falta "retornar" listas nuevas)
metodo_burbuja(insumo_caotico)

print(f"Armonía final lograda con sufrimiento cuadradito O(n2): {insumo_caotico}")
