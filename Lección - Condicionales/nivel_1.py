# Nivel 1 (Junior): La tríada if, elif, else
# Objetivo: Comprender la estructura de toma de decisiones top-down.

temperatura_actual_grados = 22

print(f"Sensor reporta: {temperatura_actual_grados}°C")

# El programa evalúa de arriba hacia abajo secuencialmente. En el momento exacto
# que encuentra una verdad, ejecuta únicamente ese bloque indentado y descarta (salta) 
# todas las demás opciones sin mirarlas.
if temperatura_actual_grados >= 30:
    print("Directiva: Hace calor crítico, encender refrigeración principal.")
elif temperatura_actual_grados <= 15:
    # 'elif' es la abreviación de 'else if'. 
    # Solo llega aquí si la condición del 'if' de arriba dio Falso.
    print("Directiva: Hace frío, encender calefactores.")
else:
    # Si NINGUNA de las condiciones anteriores se cumplió, cae en esta red de seguridad por defecto
    print("Directiva: Clima estable, mantener sistemas en reposo.")
