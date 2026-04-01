# Nivel 3 (Semiconsiderado): Insertion Sort (Acomodando Cartas en un Casino)
# Objetivo: Ver cómo ordenamos cuando nos entran de la nada y una por 1 datos volátiles, ideal y famosísimo en listas chiquitas sem-arregladas.

def metodo_cartas_insercion(mano_matriz):
    # Empezamos asumiendo que el Elemento Cero (La primerísima) ya es "Nuestra mano de cartas base"
    # Entonces iteramos jalando los elementos a partir de ella, uno a uno sacando del enorme sobre a la derecha.
    for posicion in range(1, len(mano_matriz)):
        
        # Carta jalada a insertar visualmente y analíticamente
        carta_nueva_extraccion = mano_matriz[posicion]
        
        # Iterador en Inversa: Representa la carta Inmediatamente Anterior (a mi Izquierdilla) que yo debo de voltear a comparar.
        inspector = posicion - 1
        
        # Mientras este muchacho Inspector (Hacia mi Izquierda) sea infinitamente MAYOR (Pese) a la Cartita que jale a mi mano
        while inspector >= 0 and carta_nueva_extraccion < mano_matriz[inspector]:
            
            # ¡EMPUJO AL CABEZÓN PESADO HACIA ADELANTE (HACIA MI DERECHA)! 
            # Robándole el hueco y barriéndolo un paso para el futuro
            mano_matriz[inspector + 1] = mano_matriz[inspector]
            inspector -= 1 # Sigo dando un paso visualmente MÁS hacia el pasado a la izquierda para empujar al que sigue también.
            
        # Cuando todo lo izquierdo que era GIGANTESCO fue empujado como muralla dominó hacia a mi derecha un paso...
        # Yo, desde mis anchas, cojo la cartita y la ENCAJO DE LLENO en ese santo y plácido hueco que quedó libre en la brisa.
        mano_matriz[inspector + 1] = carta_nueva_extraccion

arreglo_cartas = [12, 11, 13, 5, 6]
print(f"Robo de las cartas del Casino (Al alzar y sucias): {arreglo_cartas}")

metodo_cartas_insercion(arreglo_cartas)

print(f"Cartas acomodadísimas para el Flop: {arreglo_cartas}")
