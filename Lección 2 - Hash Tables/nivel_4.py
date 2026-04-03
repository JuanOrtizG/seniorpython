# Nivel 4 (Advanced): Colisiones y Listas Enlazadas (El Truco del "Chaining")
# Objetivo: Mitigar el evento de que dos llaves converjan al mismo espacio sin sobrescribirse la vida una a otra.

# Las "Hash Colissions" causan pérdidas monetarias multimillonarias al sobrescribir bases de datos. 
# La solución corporativa madre se llama "Seperate Chaining" (Encadenamiento).
# TRUCO: A nuestra Tabla Manual de Antes, **No la llenaremos con "Datos"**, la llenaremos 
# de "Listas Vacías" adentro. Así, si 2 Llaves coinciden en el cajón Nro 5... ¡No se pisan!, simplemente  
# le "Append" e incrustan el nuevo dato al final de la Lista que vive adentro del Cajón 5. ¡Armonía!

class HashTableSegura:
    def __init__(self, capacidad=5):
        # Ya no llenamos con 'None'. Llenamos la memoria de Listas vacías. Contenedores infinitos.
        self.mem = [[] for _ in range(capacidad)]
        
    def _hash(self, key):
        # Truco académico: Devuelve la sumatoria binaria / ASCII de los caracteres
        return sum(ord(char) for char in key) % len(self.mem)

    def set(self, key, value):
        idx = self._hash(key)
        # Ojo de Halcón Mágico: Puede que yo esté a punto de agregar algo al cajón, pero de hecho
        # el dict interno del usuario cambió su clave, debo entonces Sobrescribir (Update).
        
        casillero_listado = self.mem[idx]
        
        for mini_indice, dupla_kv in enumerate(casillero_listado):
            if dupla_kv[0] == key:
                # Si una llave idéntica preexistía, le actualizo su valor localmente
                casillero_listado[mini_indice] = (key, value)
                return 
                
        # Si la llave en ningún momento existía, es Nueva y Pura colisión natural, solo hago append sano al casillero!
        casillero_listado.append((key, value))

    def visualizar_memoria(self):
        for index, cajon in enumerate(self.mem):
             print(f"Hueco Memoria Físico [{index}]: {cajon}")


print("--- Demostración de Colisión Mitigada Perfecta ---")
segura = HashTableSegura(capacidad=3) # Capacidad deliberadamente estúpida para FORZAR y asegurar colisiones intencionales

# Dos registros idénticos
segura.set("a", "Alfa")
segura.set("b", "Beta")
segura.set("c", "Gamma")
segura.set("a", "Alfa_Corrupto_Update") # Modifica por update forzosamente
segura.set("z", "Zeus_Colisioner")     # Se estrellará el modulo y causará Encadenamiento

# ¡Un hueco termina conteniendo 2 objetos coexistiendo en paz en O(1)! 
segura.visualizar_memoria()
