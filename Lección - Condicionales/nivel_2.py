# Nivel 2 (Junior): Operadores Lógicos Semánticos (and, or, not)
# Objetivo: Combinar y cruzar múltiples condiciones usando lenguaje natural directo.

edad_usuario = 25
tiene_licencia_conducir = True
esta_alcoholizado = False

print("--- Evaluación en Sistema de Tránsito ---")

# 'and': Exige estrictamente que TODAS las condiciones conectadas sean Verdaderas.
# 'not': Es un inversor lógico (lo que era True se lee internamente como False y viceversa).
if (edad_usuario >= 18) and (tiene_licencia_conducir) and (not esta_alcoholizado):
    print("Aprobado: El conductor cumple los requisitos legales.")
else:
    print("Rechazado: Incumple normativas de tránsito.")

# --- Ejemplo de 'or' ---
dia_semana = "Sábado"

# 'or': Menos estricto. Exige que AL MENOS UNA subdivisión sea Verdadera.
# Apenas Python encuentra la primera verdad de izquierda a derecha, aprueba y deja de leer el resto.
if dia_semana == "Sábado" or dia_semana == "Domingo":
    print("Nota: El conductor viaja en tarifa de fin de semana.")
