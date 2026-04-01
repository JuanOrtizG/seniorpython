# Nivel 2 (Junior): Range, Break, Continue
# Objetivo: Control de tiempos, interrupciones drásticas y saltos lógicos.

print("--- For Range ---")
# 'range(inicio, bloqueador)' no crea una lista (eso es costoso numéricamente), 
# genera los números al vuelo. El dígito final NO es incluido nunca en Python.
for i in range(1, 4): 
    print(f"Número emitido en el rango: {i}")

print("\n--- Break (Freno total) y Continue (Ignorar y saltar) ---")
alertas_log = ["OK", "WARN", "CRITICAL_ERROR", "OK", "Bypass"]

for alerta in alertas_log:
    if alerta == "WARN":
        # Pasa inmediatamente a la siguiente alerta, sin ejecutar nada más debajo
        print("Ignorando advertencias pequeñas...")
        continue 
        
    if alerta == "CRITICAL_ERROR":
        # ¡DETONA Y MATA EL BUCLE!
        print("¡Parada Automática Iniciada! (Break)")
        break 
        
    print(f"Estado de red actual: {alerta}")
