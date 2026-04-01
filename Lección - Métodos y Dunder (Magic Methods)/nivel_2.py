# Nivel 2 (Junior): La Verdad y la Dimensión Espacial (`__len__` y `__bool__`)
# Objetivo: Extrapolar la filosofía para dar un "Tamaño Físico" a una Clase que no era Estructura de Datos real y jugar con condicionales Ciegos Truty.

class CanastaFrutalEspacial:
    def __init__(self, p_frutas_array):
        # Es una clase rara que adentra una Lista adentro.
        self.frutos_contenidos = p_frutas_array
        
    # El Built_in Nativo dictaminal 'len()' no funcionaría aquí, pues la Canasta NO ES UN ARRAY directo y causaría: "TypeError: object of type 'Canasta' has no len()".
    # Lo solucionamos delegando el protocolo 'Longitud' a nuestro placer inyectando 'len()'.
    def __len__(self):
        print("[Mágico Protocolo]: Alguien allá afuera consultó nuestro peso y profundidad. Derivando...")
        return len(self.frutos_contenidos)

    # Las clases inventadas siempre evalúan por naturaleza a 'True' incondicional para un Condicional de If ciego o Truthy...
    # (¡A menos que engañemos al sistema para que diga que es "False" si nuestra caja misteriosa adentro esta Vacía!).
    def __bool__(self):
        print("[Mágico Protocolo]: Alguien afuera intentó testear si existimos en Bool. Evaluando si contenemos semillas...")
        # Lógica: Retornaremos Verdad Absoluta, SOLAMENTE si nuestro len interno Mágico no fue dictaminado como Cero.
        return len(self) > 0


cesto_pobre = CanastaFrutalEspacial([]) # Nacida pero Vigorosamente Muerta por dentro
cesto_rico = CanastaFrutalEspacial(["🍎", "🍇", "🥑"])

print("--- Evaluación Dimensiones ('len') ---")
# Python iba a crashear, miró al interior y halló el tesoro '__len__' dejánose engatusar.
largo_entero = len(cesto_rico) 
print(f"La canasta tiene métrica de volumen dictada de: [{largo_entero}]")

print("\n--- Evaluación Confidencial Truty Condicional Inmanejable ('If Objeto:') ---")

if cesto_pobre:
    print("El cesto pobre está Lleno Lógicamente.")
else:
    # Efectivamente, como está en base Cero el Array, el dictamen __bool__ se autoevaluó en Falso, torciendo la Matrix natural.
    print("¡El Cesto Pobre está Vació Lógicamente! Lo detecté sin ver variables internas.")
    
if cesto_rico:
    print("En cambio, El cesto Rico evaluó a VERDAD SUPREMA y cruzó la puerta condicional del IF.")
