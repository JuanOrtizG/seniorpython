# Nivel 4 (Advanced): Merge Sort (El Big Data y el Sun Tzu Ciego)
# Objetivo: Partir iterativamente O(log N) y coser a sangre comparativa. Base estructural de las ciencias modernas por excelencia.

def merge_fussion_sort(bloque):
    # CASO BASE (Pared Falla): Un bloque fraccionado de 1 elemento, es en sí mismo, Ordenado porque está Solo. Se aborta fusión y devuelve eso.
    if len(bloque) <= 1:
         return bloque

    # --- FASE 1: MAGIA DE CORTE (Divide y Vencerás) ---
    centro = len(bloque) // 2 
    corte_izquierdo = bloque[:centro] # Desde inicio hasta Medio
    corte_derecho = bloque[centro:]   # Desde Medio infinito al fin

    # ¡LA RECURSIVIDAD! Mandamos y obligamos ciegamente que nuestras MItades, AÚN MAS sean cortadas infinitamente abajo por un clon
    m_izquierdo_fresco = merge_fussion_sort(corte_izquierdo)
    m_derecho_fresco = merge_fussion_sort(corte_derecho)

    # --- FASE 2: EL ENSAMBLAJE DE COSTURA POST-ABISMO ---
    return tejedor_algoritmico(m_izquierdo_fresco, m_derecho_fresco)

def tejedor_algoritmico(lado_a, lado_b):
    array_sanada = []
    puntero_a = 0
    puntero_b = 0
    
    # Hacemos duelo de pistolas
    while puntero_a < len(lado_a) and puntero_b < len(lado_b):
        if lado_a[puntero_a] < lado_b[puntero_b]:
            array_sanada.append(lado_a[puntero_a])
            puntero_a += 1
        else:
            array_sanada.append(lado_b[puntero_b])
            puntero_b += 1
            
    # El bucle anterior paró si un lado se DESANGRO y agotó todo su ejército.
    # Por ende, el Otro lado debió quedar con los Generales Sobrevivientes. 
    # Como los sobrevivientes siempre deben ser Mayores inquebrantablemente, 
    # simplemente anexamos todos esos inyectándolos atrás del culo final de la lista!
    array_sanada.extend(lado_a[puntero_a:])
    array_sanada.extend(lado_b[puntero_b:])
    return array_sanada

# ----------------------------
matriz_compleja = [38, 27, 43, 3, 9, 82, 10]
print(f"Estado Inicial Fúrico Inmanejable: {matriz_compleja}")
resultado_puro_merge = merge_fussion_sort(matriz_compleja)
print(f"Estado Final Magistralmente Divino Divisorio (N log N): {resultado_puro_merge}")
