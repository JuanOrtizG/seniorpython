# Nivel 5 (Senior/Architect): Magic Methods de Casting Custom (Dunders)
# Objetivo: Diseñar y educar sobre cómo reaccionan las Estructuras que escribas frente al cast dictado por la interfaz central (Dunder Metodology).

class EstructuraDineral:
    """Implementa Dunders (Doble-Underscores para engranar con el Core Python de tipo Casting)."""
    
    def __init__(self, billetes_fijos: int, centavos: float):
        self._dinero = billetes_fijos + centavos # Privacidad en encapsulado
        
    def __int__(self):
         # Qué ocurre si alguien afuera llama int(este_objeto_corporativo)
         return int(self._dinero)
         
    def __float__(self):
         # Si le hacen un float(objeto_corp)
         return float(self._dinero)
         
    def __bool__(self):
        # Permite colocar el objeto mismo en una sentencia 'if este_objeto:' sin estallar
        # Si tienes menos de O pesos, devuelve Boolean False explícito.
        return self._dinero > 0
        
    def __str__(self):
         return f"[{self.__class__.__name__} >> Bóveda {self._dinero} USD]"
         

# Inicialización
boveda_financiera = EstructuraDineral(billetes_fijos=3000, centavos=55.51)

# En pleno pipeline, un microservicio exige obligatoriamente solo INT puro.
# El Backend manda el objeto a castearse usando tu definición arquitectónica base `__int__`.
print("Transmutación Entera Intencionada:", int(boveda_financiera), type(int(boveda_financiera)))

print("Transmutación Decimal Obligatoria:", float(boveda_financiera), type(float(boveda_financiera)))

# El evaluador __bool__ funciona silencioso detrás de escenas
if boveda_financiera:
    print("Autorizado: Los ingresos de esta clase reportan mayorías a 0 en Bóveda (Retorno Bool True)")

print("Transmutado por __str__ visual al vuelo:", boveda_financiera)
