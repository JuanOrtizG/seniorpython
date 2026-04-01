# 02_memoria_yield_vs_return.py
# Nivel 2: La ventaja principal (Eficiencia de Memoria)
# ¿Por qué no usar simplemente una lista y un return?

# --- Forma Tradicional (MALA para datos grandes) ---
def generar_lista_numeros(maximo):
    resultado = []
    for i in range(maximo):
        resultado.append(i) # Se guardan todos los valores en la Memoria RAM a la vez
    return resultado 

# --- Forma con Yield (EXCELENTE para datos grandes) ---
def generar_numeros_yield(maximo):
    for i in range(maximo):
        yield i # Devuelve uno, pausa, y al iterar devuelve el otro (Casi no gasta RAM)

print("--- Tradicional ---")
lista_completa = generar_lista_numeros(5)
print(f"Lista completa en memoria: {lista_completa}")

print("\n--- Con Yield ---")
generador = generar_numeros_yield(5)
print(f"Objeto creado: {generador}") # No calcula nada hasta que se lo pides

# Un bucle 'for' llama a 'next()' de forma invisible por nosotros
for numero in generador:
    print(f"Número procesado: {numero}")
