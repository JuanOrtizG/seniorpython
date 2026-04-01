# Nivel 4 (Advanced): La Herencia Múltiple y el Laberinto Estructural MRO (Demasiados Padres)
# Objetivo: Construir un híbrido genético e inferir cómo el MRO (Method Resolution Order) decide cuál padre reescribe a cual si chocan entre sí y la magia de los 'Múltiplex de Sangre'.

# Python es de los escasísimos lenguajes del mundo junto con C++ que permiten y alaban 
# matemáticamente que "Un Instancio Pueda Poseer A DOS PADRES CREADORES GOBIERNOS DIRECTOS TOTALES AL MISMO MICROTIEMPO." 
# (Java lo prohíbe de manera tajante para evitar crasheos caóticos lógicos eternos y el problema del Diamante).

class EntidadVoladoraAerea:
    """Padre Genético 1: Capacidad Aerodinámica."""
    def desplazar_cuerpo(self):
         return "*Aletoso vuelo de aire cortado en cinergía.*"
         
    def respirar(self):
         return "*Respira Oxígeno en alta estratosfera limpiamente.*"

class EntidadDepredadoraTerrestre:
    """Padre Genético 2: Capacidad de Garras Caza y Terrícola Absoluta."""
    def dar_un_zarpazo_asesino(self):
         return "*Crack... Zarpazo de desgarro de carne violento 300 Dano Físico.*"
         
    def respirar(self):
         return "*Aumenta el respiro jadiento pulmonar tras oler la enorme Presa base y la caza.*"


# EL HIJO MUTANTE DE DOBLE ADN.
# Adquiere todos los verbos y variables del Aerodinámico (Izquierda) y Al MISMO SEGUNDO del Terrestre Asesino (Derecha).
class CriaturaQuimeraBestial(EntidadVoladoraAerea, EntidadDepredadoraTerrestre):
    pass


# --------- ENSAYO DEL CHIMERIC BIO-MUTANT -----------
dragon = CriaturaQuimeraBestial()

print("--- Desplegando Híbrido al Sistema ---")

# Asimiló al depredador (El papito numero 2 a su derecha Genética constructora)
print(f"[+] Depredación Clandestina Adquirida P.2: {dragon.dar_un_zarpazo_asesino()}")

# Asimiló al volador (El papito numero 1 a la Izquierda Genética constructora arriba)
print(f"[+] Elevación Aerodinámica de Salto P.1: {dragon.desplazar_cuerpo()}")


print("\n--- LA PARADOJA EXISTENCIAL DEL M.R.O. (LA MUERTE) ---")
# Dilema Apocalíptico Matemático: Tanto el Papito 1 (Aire) TIENE E IMPLEMENTÓ una función "respirar()"... y el
# Papito 2 (Depredador)... ¡TAMBIÉN TIENE OTRO CÓDIGO LLAMADO EXACTITO 'respirar()'! Dos genomas duplicados y cruzados con resultados diferentes...
# Cuando llamo a `dragon.respirar()`, ¿A cual padre demonios le hace caso la super-computadora interna? ¿Chocan o Explota?
# Respuesta Oficial Absoluta Arquitectónica -> MRO. Le hará caso a papá de la izquierda: el de `(EntidadVoladoraAerea, ...)`

print(f"[¿Cómo respira el engendro? Respuesta Matemática MRO dictada de Python Izquierda/Derecha]:")
print(f"=> {dragon.respirar()}")
