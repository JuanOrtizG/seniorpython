# Nivel 2 (Junior): La Sangría (Indentación) y Bloques de Código
# Objetivo: Entender visual y mecánicamente cómo la indentación define "padres e hijos".

nivel_energia = 100

print("Analizando energía del sistema...")

# Los dos puntos ':' indican que estamos abriendo un bloque hijo.
# Lo que esté debajo DEBE usar espacios o tabs (siempre 4 espacios por regla general).
if nivel_energia > 50:
    # --- Inicio de Bloque Indentado ---
    print("Sistemas en estado óptimo.")
    print("El núcleo está estable.")
    # --- Fin de Bloque Indentado ---
else:
    # Este bloque solo se ejecuta si la condición de arriba es falsa
    print("Alerta: Energía baja.")

# Esta línea no tiene espacios al inicio, por lo tanto, no pertenece
# al 'if' ni al 'else'. Se ejecuta siempre al final.
print("Análisis terminado.")
