# Nivel 4 (Advanced): La Píldora Mágica Syntáctica y el Dios de la Pausa (Yield Base)
# Objetivo: Eliminar todo el asqueroso, horripilante, largo y verboso código de Clases OOP del Nivel 2 (Dunder iter, y next), simplificándolo a nivel Pythonic con la instrucción `yield` C-Basada.

# RETO DE RESUMEN: En Python NUNCA verás a la gente usar clases con __iter__ ni __next__ manualmente como hicimos porque duele los dedos...
# Para eso los programadores base de C inventaron los "Generators Functions" (Funciones Generadoras).

# FÍJATE cómo en 5 miseras líneas logramos TODA la parafernalia de OOP inmensa anterior:
def creador_perezoso_de_contadores_limites_yield(techo_maximo):
    contador_estado = 1
    
    # Arrancamos bucle infinito simulado pero con freno impuesto
    while contador_estado <= techo_maximo:
         
         # =============== EL CLIMAX C++ =========================
         # A diferencia del Return Clásico (Que mata, barre con lanzallamas y Cierra todas las variables de Memoria de toda la función de por vida al invocarse)...
         # El 'yield' NO mata nada... El 'yield' congela la Función completa de cabeza a pies, congela todas sus variables en memoria, Escupe el Resultado pa fuera en bandeja,
         # Y SE ECHA A DORMIR Y PAUSAR AHÍ MISMO MILIMÉTRICAMENTE EN ESA LÍNEA Y ESPACIO ESPERANDO AL SIGUIENTE LLAMADO LOOP EXTERNO PARA RELOCALIZAR E INICIAR LA LECTURA.
         yield contador_estado
         # =======================================================
         
         # Si la función es VUELTA A INVOCAR o el lazo externo 'Cobra un Tícket Next'... Python descongela el motor e inicia la lectura a partir de ESTA LÍNEA HACIA ABAJO AUTOMAGICAMENTE!
         contador_estado += 1

# ¿Viste esa simpleza hermosa sin '__next__' ni de raising exceptions? 
print("--- Generator Function Pausables Puras Creadas ---")

gen_rapido = creador_perezoso_de_contadores_limites_yield(4)
print(f"Al invocar Funciones con Yield... NO devuelven el resultado final. Devuelven un Objeto Generador Clandestino Suspendido en Trampa: \n-> {gen_rapido}\n")

# Se comporta y auto-sana como cualquier Iterador puro que vimos sin que hayamos tecleado iter() nosotros!
for val in gen_rapido:
    print(f"Salida del Huevo Generado: {val}")

# Yield cambió al mundo porque permitió iterar archivos masivos de Excel (De a una fila a la vez y olvidándola de memoria en RAM a puras pausas lazy).
