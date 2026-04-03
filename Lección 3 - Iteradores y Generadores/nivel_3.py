# Nivel 3 (Semiconsiderado): Iterabilidad Infinita Inconsistente y la Inmortalidad (Generador Manual)
# Objetivo: Forzar el concepto de "Lazy Evaluation" al punto de correr un Iterador de billones de años sin jamás consumir 1 solo byte extra de Memoria RAM.

import time

# En el anterior Nivel teníamos un Techo y el Paro (Raise StopIteration).
# ¿Y si deliberadamente jamás levantamos esa condición? Obtenemos el Santo Grial. Un Generador Eterno.
class GeneradorNumerosParesAbsolutos:
    def __init__(self):
         # Inicializamos el núcleo parejo
         self.semilla_par_actual = 0
         
    def __iter__(self):
         return self

    def __next__(self):
         # Jamás hay if... Jamás hay techo de límite.
         
         # Congelamos temporalmente
         resultado_export = self.semilla_par_actual
         
         # Transmutamos hacia el futuro matemático 2 casillas
         self.semilla_par_actual += 2
         
         # Imprimiremos esto para que tú, humano, notes cada salto subyacente de CPU
         print(f"[Obrero Kernel en Background]: Semilla Pares Auto-Mantenida hacia Cifra [{self.semilla_par_actual}].")
         
         return resultado_export


print("--- Instanciando Matriz Matemática de Pares Infinita en OOP ---")

# ¡AQUÍ ESTÁ LA BELLEZA! Si esto fuera una Lista '[]' infinita de pares, la computadora crashearía 'MemoryError' intentando crear millones de datos al mismo tiempo antes de correr ni una linea.
generador_magico = GeneradorNumerosParesAbsolutos()

# El for loop nunca para... hasta que yo, externo, le ordeno `break`.
for nro_del_abismo in generador_magico:
     print(f"Usuario Frontal Desplegando Info O(1): -----> {nro_del_abismo} <----")
     time.sleep(0.5)
     
     # Freno Hacker Humano
     if nro_del_abismo >= 10:
         print("¡Rotura Cúbica Humana Solicitada Break de Abismos! (Salvando la CPU de iterar eternamente hacia eones)")
         break
