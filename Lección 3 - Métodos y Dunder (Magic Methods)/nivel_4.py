# Nivel 4 (Advanced): Rich Comparisons (Resolución de Conflictos Lógicos)
# Objetivo: Extender la capacidad del motor de Python para que pueda aplicar Sorted(), min(), max() libremente a nosotros de forma natural enseñándole cómo dirimir.

class DeportistaOlimpico:
    def __init__(self, nombre, medallas_oro_count, tiempo_carrera_ms):
        self.nombre = nombre
        self.oro = medallas_oro_count
        self.tiempo_ms = tiempo_carrera_ms

    def __repr__(self):
        return f"{self.nombre} ({self.oro} Medals)"

    # --- MAGIA DUNDER: Greater Than (>) ---
    # ¿Quién es MEJOR deportista? 
    def __gt__(self, other_competitor):
        print(f"[Cámara Lenta Dunder]: ¿Evaluando si {self.nombre} es Superior LogicoA > B a competir contra {other_competitor.nombre}?")
        # Lógica Fija De Negocio Absoluto: Será matemarticamente "Superior y Mayor > " el que Ostente más oros innegablemente.
        if self.oro == other_competitor.oro:
            # SI EMPATAN EN OROS, será matemáticamente Superior paradójicamente el ente que registró el tiempo de velocidad MÁS corto de vida!
            return self.tiempo_ms < other_competitor.tiempo_ms
            
        return self.oro > other_competitor.oro

    # --- MAGIA DUNDER: Equal To (==) ---
    def __eq__(self, other):
        # Para mí, son iguales EXCLUSIVAMENTE si tienen el mismo maldito nombre de ficha y tiempo exacto (Clones puros).
        return self.nombre == other.nombre and self.tiempo_ms == other.tiempo_ms


corredor_a = DeportistaOlimpico("Usaint F.", medallas_oro_count=5, tiempo_carrera_ms=900)
corredor_b = DeportistaOlimpico("Bolt Max.", medallas_oro_count=5, tiempo_carrera_ms=880)

print("--- Intervención Mayor a Que... (Dunder __gt__) ---")
print(f"Competidor 1: {corredor_a}")
print(f"Competidor 2: {corredor_b}")

# Puesto que Ambos tienen 5 Oros rotundos, la magia reescripta adentro de GT dice 
# que el algoritmo matemático evaluará secretamente desempatando para ver e investir al de (Menor Récord ms Absoluto).
# Bolt Max (880ms) contra Usaint (900ms).
if corredor_a > corredor_b:
    print(f"\n=> Veredicto Matrix Físico: {corredor_a.nombre} es el ganador Absoluto Matemático!")
else:
    print(f"\n=> Veredicto Matrix Físico: {corredor_b.nombre} se proclama como matemáticamente Supremo por el Dunder!!")

print("\n--- Efectos Secundarios Adicionales (El Sorting) ---")
carrera = [corredor_a, corredor_b]

# EL PODER SUPREMO: ¡Al reescribir e infiltrar los Dunders (> y <), Python por fín nos permite a nosotros poder usar Built-ins Gigantes como '.sort()' de la nada Ciegamente en nuestras clases y él sabrá qué pitar!!.
carrera.sort(reverse=True) # Los acompleja y los ordena usando de secretamente nuestra brujula '__gt__' destras de camaras.
print(f"La carrera se acomodó automaticamente ordenadamente en Ranking de podios: \n{carrera}")
