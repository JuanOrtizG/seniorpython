# 04_pipeline_data.py
# Nivel 4: Cadenas de generadores (Pipelines)
# 
# Los generadores se pueden pasar como argumento a otros generadores.
# Esto nos permite procesar datos como si fuera una "fábrica por ensamblaje",
# aplicando múltiples transformaciones a un mismo elemento.

# Paso 1
def generar_numeros():
    for i in range(1, 6): # Del 1 al 5
        yield i

# Paso 2
def elevar_al_cuadrado(generador_previo):
    for numero in generador_previo:
        yield numero ** 2

# Paso 3
def convertir_a_texto(generador_previo):
    for numero in generador_previo:
        yield f"El resultado de la operación es: {numero}"

# --- Construimos la fábrica conectando las tuberías (pipelines) ---
paso1 = generar_numeros()
paso2 = elevar_al_cuadrado(paso1)
paso3 = convertir_a_texto(paso2)

# Ojo: Hasta este punto NO HA PASADO ABSOLUTAMENTE NADA. 
# La PC solo ha preparado las instrucciones.

print("--- Pipeline encendido ---")
# Cuando empezamos a iterar 'paso3', este le pide a 'paso2', y este le pide a 'paso1'
for resultado in paso3:
    print(resultado)
