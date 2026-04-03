# Nivel 1 (Junior): La Cuenta Regresiva de la Muerte
# Objetivo: Diseñar nuestra primera función que aterrice sin estrellar el avión.

import time

def autodestruccion_secuencial(segundos: int):
    # --- REGIONALIZACIÓN: EL CASO BASE (El Freno) ---
    if segundos <= 0:
        print("\n💥 ¡BOOOOM! ¡Iniciando autodestrucción de la central de datos! 💥")
        
        # 'return' vacío asume como si expulsaras hacia arriba el freno general de los motores
        return 
        
    # --- REGLA NORMAL ---
    print(f">> Cuenta regresiva en: {segundos}...")
    time.sleep(0.5)
    
    # --- LA MAGIA RECURSIVA ---
    # La misma función invocándose, PERO alteramos obligatoriamente la variable hacia la extinción (-1).
    # Si olvidáramos el -1, el parámetro entraría y entraría siendo el mismo número estático y el `If` de Freno arriba JAMÁS daría verdad, rompiendo la PC entera.
    autodestruccion_secuencial(segundos - 1)


print("--- Control Secuencial Centralizado ---")
autodestruccion_secuencial(5)
