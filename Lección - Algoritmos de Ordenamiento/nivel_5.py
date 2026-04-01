# Nivel 5 (Senior/Architect): Quick Sort en Pythonic Way Moderno 110%
# Objetivo: Replicar el mítico Algoritmo QuickSort en apenas 4 Mágicas líneas ultra poderosas aprovechando Comprehensions.

# QuickSort domina inmensos Arrays mejor que Merge en su mayoría porque en memoria in-situ 
# (Misma RAM sin usar Array clon) no gasta CPU re-pegando Arrays en RAM como lo hacia el Pobre Merge.

def rapido_sort_intox(blob_gigante):
    # Caso Bloqueo Recursivo Final
    if len(blob_gigante) <= 1:
        return blob_gigante
        
    else:
        # PÍLDORA DEL CAOS (El Pivote). Elegiremos ingenuamente al Señor del Medio siempre y 
        # forzamos a TODO el maldito universo alrededor de este Tonto Ente.
        pivot_arbitrario = blob_gigante[len(blob_gigante) // 2]
        
        # Filtramos (Usando List Comprehension ultra-optimizadas en C subyacente de Python)
        # Metemos en el calabozo a todos los pitufos chiquitos ignorando el ID del Pivot si se toparon, en la jaula IZQUIERDA.
        enanos_pobres = [x for x in blob_gigante if x < pivot_arbitrario]
        
        # Puede haber clones o gemelos malditos idénticos absolutos a nuestro Señor Pivote. Los agrupamos en la corte real al medio.
        igualmente_dioses = [x for x in blob_gigante if x == pivot_arbitrario]
        
        # Los Titanes o Monstruos más grandes y cabezones a él, los forzamos y exiliamos violentos encadenados al sector EXTREMO DERECHO
        titanes_exiliados = [x for x in blob_gigante if x > pivot_arbitrario]
        
        # ¿Y ahora? RECURSIÓN! Que vuelvan a picarse entre ellos hasta morir en los casos Base...
        return rapido_sort_intox(enanos_pobres) + igualmente_dioses + rapido_sort_intox(titanes_exiliados)


print("--- El Asesino Serial de Tiempo (QuickSort Modern Pythonic Edition) ---")

array_sucia = [10, 7, 8, 9, 1, 5, 8, 9, 15, -4, 0]
print(f"Víctima Corrupta Cruda inicial detectada: {array_sucia}")

# Al ser In-Liner List comprehensions, este método destilado de algoritmos brilla
purificacion = rapido_sort_intox(array_sucia)

print(f"Arreglo Inmaculado por QuickSort velozmente despachado y liquidado: {purificacion}")
