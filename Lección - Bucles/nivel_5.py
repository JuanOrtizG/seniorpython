# Nivel 5 (Senior/Architect): Generadores (Ahorro Masivo RAM) y For-Else
# Objetivo: La cláusula misteriosa y optimización brutal en servidores y Big Data.

print("--- El Misterioso Bloque 'for-else' ---")
# En Python, el bucle For tiene un 'else' acoplado al final.
# Única Regla de Comportamiento: El bloque 'else' se va a ejecutar ÚNICAMENTE
# si todo el for recorrió sus datos con tranquilidad CERO interrupciones de freno (break).
# Es invaluable para lógicas de "Búsquedas Exhaustivas sin encontrar nada".

objetores = ["ok", "ok", "ok"] # Cambia un "ok" a "error" y mira la magia
for analisis in objetores:
    if analisis == "error":
        print("[!] Corrupción estructural detectada. Frenando operación.")
        break
else:
    # Esto corre porque jamás se ejecutó el break.
    print("[✓] Exhaustivamente limpio: Pasó la auditoría al 100%. Moviendo a base de datos...")


print("\n--- Generador Express (Generator Expressions) ---")
# Una lista inmensa destruiría la RAM. En vez de usar corchetes [] como en
# la list comprehension, usa paretesis (). Se crea un motor "lazy-evaluation".
un_millon = 1_000_000 
memoria_eficiente = (n * 2 for n in range(un_millon))

print(f"¿Notaste que no hubo pausa infinita de carga? Objeto: {memoria_eficiente}")
print("Extracción Puntero #1:", next(memoria_eficiente))
print("Extracción Puntero #2:", next(memoria_eficiente)) # Mide los impactos al vuelo sin cargar de la nada.
