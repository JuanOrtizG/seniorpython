# Nivel 2 (Junior): El Poderoso Walkie-Talkie Matrix de `super()`
# Objetivo: El hijo modifica brutalmente su constructur 'Init', pero pide prestada ayuda base del Constructor Paterno que aplastó.

class ArmaAtaqueFisica:
    """Padre Genérico"""
    def __init__(self, iny_poder_ataque_general, iny_vida_base_reparable):
        self.damage = iny_poder_ataque_general
        self.condicion_estado = iny_vida_base_reparable
        print("=> [Log Paterno Subyacente]: Estructura de arma Genérica nacida forjada y registrada en Matrix interna base satisfactoria.")
        
    def romper_descastar_filo(self):
        self.condicion_estado -= 5

# --- HIJO ESPECIALIZADO Y DEMANDANTE ---
# Al declarar nuestro Propio init Adentro del hijo... DESTRUIMOS, APLASTAMOS Y EXTINGUIMOS el comportamiento del PADRE ARRIBA ABSOLUTO!
class EspadaMagicaHielo(ArmaAtaqueFisica):
    # Aquí nuestro molde hijo dice: "Ah papá... Tu 'Init' solo me servía y obligaba a pedir (Ataque y Condición). Pero yo no soy normal... "
    # "Yo por mis ovarios/voluntad exijo que además me pasen la POTENCIA_MÁGICA desde 0 o colapsaré como Arma de Hielo... "
    def __init__(self, su_poder_ataka, su_status_salud, su_potencia_frio):
        
        # EL WALKIE-TALKIE EXTRATEMPORAL. 
        # Ya que te sobreescribí y te maté papá (al usar 'def __init__' en mi plano), NO quiero hacer tu trabajo perdiendo la elegancia y tecleando inútilmente `self.damage = X` 2 veces por puro capricho y repetir código de 400 hojas... 
        # Solo hago super().__init__() que significa: "Llama y descongela tu Función Original Pasada con estos datos que te inyecto y manéjalo todo en el fondo por tu cuenta".
        super().__init__(su_poder_ataka, su_status_salud)
        
        # Yo únicamente a nivel local me destinaré tiempo y RAM a hacer mi especialidad individual loca que no existía antés:
        self.damage_freeze = su_potencia_frio
        print("=> [Log Hijo Derivado y Singular]: Se culminó la inyección local del poder de Frío exitosamente.\n")


arma_subzero = EspadaMagicaHielo(su_poder_ataka=80, su_status_salud=100, su_potencia_frio=2500)

print(f"Lectura de Scanner ArmaHijaViva: Poder Física Genérica Ancestral asimilida de DiosBase: [{arma_subzero.damage}]")
print(f"Lectura de Scanner ArmaHijaViva: Poder Mágico Aislador Clandestino de su clase particular: [{arma_subzero.damage_freeze}]")
