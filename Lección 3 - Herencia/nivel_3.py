# Nivel 3 (Semiconsiderado): Polimorfismo Fuerte (Sobrescritura - Override Operacional)
# Objetivo: Clases múltiples hijas asimilando el misísimo comportamiento base ancestral pero transmutándolo o retorciéndolo a voluntad de forma que cada uno haga cosas insuperablemente distintas, todo unificado uniformemente en 1 script loop. (La Base Polimorfa).

class VehiculoMatriz:
    def operar_locomocion_motorizada(self):
        """Padre. La única regla: Debo decir de facto 'Brumm Base' porque soy Motor en plano existencial."""
        return "BRUMMMMM BASE MOTOR MANTENIBLE."


class TrenVagonesElectricos(VehiculoMatriz):
    # SOBREESCRITURA (OVERRIDE): Me robé tú método sin esfuerzo invocándolo matemáticamente IDÉNTICO, pero aplasto toda tu lógica estática por MI PODER.
    def operar_locomocion_motorizada(self):
         return "CHU - CHU - CHU... Deslizamiento eléctrico sobre riel imantado activo en curso supersónico."

class CocheSedanExplosion(VehiculoMatriz):
    def operar_locomocion_motorizada(self):
        return "RUMMMM_BBBBB... Combustión micro explosiva inyectada consumida en aceleración 10K/Mts."

class AvionJetSkyRider(VehiculoMatriz):
    def operar_locomocion_motorizada(self):
        return "SWOOSHHSSS... Turbinas de propulsión de viento rotando y elevación antigravitacional total."

# --------------------------------

# En lugar de hacer una abominable fila de 40 'If un auto es Moto asume Brrr', 'Elif auto es Tren asume Chu' (Altísimo gasto técnico en código que engorda e implota servidores en la vida real), 
# la Programación O.O (OOP) nos deja agolpar la flota entera y decirles: "Díganme cómo hacen su locomición a TODOS USTEDES POR IGUAL EN UNA FUNCIÓN Y QUE DIOS DISCIERNA!".

mega_flota_universal = [
    CocheSedanExplosion(), 
    TrenVagonesElectricos(), 
    AvionJetSkyRider(),
    VehiculoMatriz() # Puse incluso al plano Original Abuelo Padre por diversión.
]

print("---- SINFONÍA DE MOTORES START POLIMÓRFICA LOGISTIC ----")

for maquina in mega_flota_universal:
     # La maravilla del Polimorfismo es que CADA OBJETO en este iterador asimila internamente qué rayo es (Yo soy Tren) y sabe qué variante única aplicar individualmente...
     # ...mientras yo en la consola unifiqué la invocación a la misma y gloriosa orden maestra unísona global `operar_locomocion...`  Ahorro 4 Millones de if(x == type).
     sonido_identitario_al_aire = maquina.operar_locomocion_motorizada()
     print(f"|> Sonar => {sonido_identitario_al_aire}")
