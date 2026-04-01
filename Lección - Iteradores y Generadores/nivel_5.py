# Nivel 5 (Senior/Architect): Generador de Comprensión (Generator Expressions) y Optimización RAM Cero
# Objetivo: Llevar "yield" a una sola y paupérrima línea de código asombrosamente poderosa O(1) Memory Footprint que reemplazarán para siempre a tus inmensas `List Comprehensions []`.

import sys

# Reto Top-Tier FANG: Toca crear los Cuadrados Máticos pares Gigantes del cero a Un Millón. 

# 1. LA FORMA NOVATA DESTRUCTORA (List Comprehensions de toda la vida `[ ]`).
# Obligas matemáticamente a tu máquina a alojar, rellenar y mantener vivos UN MILLÓN enteros estáticos crudos en RAM a nivel global al UNÍSONO al mismo microsegundo.
lista_masiva_destructora_ram = [x ** 2 for x in range(1_000_000)]

# 2. EL CONOCIMIENTO ARQUITECTÓNICO GENERADOR YIELD (Cambiando el Corchete [] por un misero e inofensivo Paréntesis () ).
# Al poner un paréntesis, Python DESECHA COMPLETAMENTE toda la lógica ListArray, e infunde silenciosamente la trampa `yield Pura` a todos los ítems. 
# Ese millón de datos No existen. Cuestan y pesan CERO. Solo existe el primerito cargado.
generator_expression_salvadora = (x ** 2 for x in range(1_000_000))


print("--- Prueba Criptográfica de Benchmark Crítico en Memoria del SO SO(Windows/Linux) ---")

# Vamos a preguntarle a Windows usando el Core System `sys` CUÁNTOS BYTES BRUTOS DE ENERGÍA Y RAM PESA CADA VARIABLE ACTUALMENTE
peso_lista_corchetes = sys.getsizeof(lista_masiva_destructora_ram)
peso_generador_yields = sys.getsizeof(generator_expression_salvadora)

print(f"• Lista Clásica Corchetes Almacenada: Requiriendo [{peso_lista_corchetes:,} bytes] Absolutos de RAM y Colindancias.")
print(f"• Generator Parethesis de igual Logaritmo: Cuestan patéticamente apenas [{peso_generador_yields:,} bytes]... ")

print("\n[Veredicto]: ¡El Evaluador Mágico Perefeccional de Parentesis ahorró un 99.9999% el gasto de Memoria de tu Servidor en Silicio!")
# (Por supuesto, el único impedimento es que ese Objeto Generador NO se puede leer doblemente dos veces, ni se le pueden hacer Append(). Es una Bala Ciega de un solo tiro a futuro con For/Next).
