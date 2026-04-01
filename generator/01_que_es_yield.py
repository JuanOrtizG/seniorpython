# 01_que_es_yield.py
# Nivel 1: Concepto Básico
#
# Un generador es una función que recuerda por dónde se quedó.
# En lugar de usar 'return' que termina definitivamente la función,
# usamos 'yield' que simplemente la PAUSA y entrega un valor.

def mi_primer_generador():
    print("Iniciando la función...")
    yield 1  # La función se pausa aquí y entrega el 1
    
    print("Continuando después del 1...")
    yield 2  # Se vuelve a pausar aquí
    
    print("A punto de terminar...")
    yield 3

# Para usarlo, no basta con llamar la función, hay que crear el objeto:
generador = mi_primer_generador()

print("--- Nivel 1 ---")
# Usamos 'next()' para pedirle al generador que avance hasta el siguiente 'yield'
print("Valor entregado:", next(generador)) 
print("----------------")
print("Valor entregado:", next(generador)) 
print("----------------")
print("Valor entregado:", next(generador)) 
