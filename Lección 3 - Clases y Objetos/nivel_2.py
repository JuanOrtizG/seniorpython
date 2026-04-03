# Nivel 2 (Junior): Memoria Compartida (Atributos de Clase vs de Objeto Singular)
# Objetivo: Conocer la trampa de memoria global de clase contra la memoria instancial privada.

class CentralAstronautica:
    # ---------------------------------------------
    # 1. ATRIBUTO DE LA *CLASE GLOBAL* MACRO:
    # Se redacta colgando por fuera directamente de los Init, vive permanentemente solo flotando dentro del Molde/Plano abstracto en sí.
    # Esta base SIEMPRE SIEMPRE se va a COMPARTIR exactísimamente igual para el 100% infinito de todos los Objetos mutantes nacidos desde de este Molde.
    mision_gubernamental = "Mars Rover Alpha 2" 
    fondos_aprobados_dolares = 500000 
    # ---------------------------------------------

    def __init__(self, astronauta_nombre):
        # ---------------------------------------------
        # 2. ATRIBUTO DE *INSTANCIA* CLON:
        # Pasa unicamente por "Self" (El yo), Cada clon nacido tiene sus PROPIO conjunto de genes, ADN, 
        # sin importar nada. Su nombre es inmutable e impermutable para las otras entidades gemelas nacidas de este padre en la matriz.
        self.tripulante_físico = astronauta_nombre
        # ---------------------------------------------
    
    def reportar_balance_mision(self):
         # Nota Crítica Cíclica: Un hijo *PUEDE* leer e invocar los Atributos globales de clase del Padre usando a Self sin problemas.
         print(f"🚀 Cadete {self.tripulante_físico} listísimo para la misión masiva en bloque conjunto => << {self.mision_gubernamental} >>")


print("--- Nacimiento Gemelos Clones ---")
astro_1 = CentralAstronautica("Yuri")
astro_2 = CentralAstronautica("Niel")

astro_1.reportar_balance_mision()
astro_2.reportar_balance_mision()

print("\n--- Catástrofe Global de Mutación ---")
# ¿QUÉ PASARÍA SI EL GOBIERNO ALTERA LA MEMORIA DEL PLANO UNIVERSAL GLOBAL CENTRAL DESDE AFUERA MATANDO LOS FONDOS A CERO?
CentralAstronautica.fondos_aprobados_dolares = 0

print(f"Al ver los bolsillos aislados de 'Yuri', su saldo mágicamente es: => ${astro_1.fondos_aprobados_dolares}")
print(f"Y los de 'Niel', inevitable y telequinéticamente son: => ${astro_2.fondos_aprobados_dolares}")

# LECCIÓN MAGISTRAL: 
# Si defines variables afuera del __init__, cambias Una vez y matas y clonas el impacto en los 100000 objetos vivos hijos. 
# Si usas Self. en el init, cada ser es un ente libre de destino sin afectaciones mutuas globales de clones colindantes (Thread-safes).
