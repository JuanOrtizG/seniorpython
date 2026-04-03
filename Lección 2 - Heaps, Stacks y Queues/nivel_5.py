# Nivel 5 (Senior/Architect): Construir una Priority Queue Operacional (Tuplas Truco)
# Objetivo: Vincular objetos arbitrarios empresariales a niveles de Prioridad Numéricas.

import heapq
from dataclasses import dataclass, field
from typing import Any

# Reto Corporativo: En Nivel 3 vimos como Heap ordena simples números. ¿Cómo ordenamos Operaciones de pacientes enteras?

@dataclass(order=True) # order=True activa la magia operatoria base de las DataClasses (<,>)
class CargoHospitalario:
    # 1. Este será nuestro escudo ordenador que medirá las prioridades con Heap. (1 = Muerto Inminente, 50 = Uña rota)
    nivel_prioridad: int 
    
    # El truco maestro: 'field(compare=False)' hace que si hay 2 niveles de prioridad IDÉNTICOS, 
    # Python no crashee intentando comparar e interpolar inútilmente quién es mayor (El 'String Juan' vs el 'String Ana'?)
    detalles_paciente: Any = field(compare=False)


class SalaUrgencias:
    def __init__(self):
        self._monticulo_quirurgico = []

    def ingresar_paciente(self, cargo: CargoHospitalario):
        # heappush asume que el objeto base puede sobreponerse. 
        # Como es dataclass con order=True y la llave Prioridad primero, funciona inmaculado.
        heapq.heappush(self._monticulo_quirurgico, cargo)

    def atender_inmediato(self):
        """Retorna instantáneamente O(1) la tarea más demandante del momento en el sistema."""
        try:
             candidato = heapq.heappop(self._monticulo_quirurgico)
             print(f"-> Operando de urgencia prioritaria: {candidato}")
             return candidato
        except IndexError:
             # Si no hay pacientes, la heappop salta fuera de índice del Array en Blanco. Atrapado.
             print("-> Quirófanos Vacíos y Limpios.")
             return None


if __name__ == "__main__":
    hospital = SalaUrgencias()
    
    print("--- Ingresos del Sistema ---")
    hospital.ingresar_paciente(CargoHospitalario(nivel_prioridad=40, detalles_paciente="Rodilla dislocada."))
    hospital.ingresar_paciente(CargoHospitalario(nivel_prioridad=1, detalles_paciente="[⚠️] Infarto masivo al miocardio..."))
    hospital.ingresar_paciente(CargoHospitalario(nivel_prioridad=10, detalles_paciente="Accidente en moto en avenida azul."))
    print("Múltiples pacientes ingresados al buffer.\n")
    
    # Fíjate cómo la CPU extrae el Nivel 1 A PESAR de que lo ingresamos en medio de lógicas! 
    hospital.atender_inmediato()
    hospital.atender_inmediato()
    hospital.atender_inmediato()
