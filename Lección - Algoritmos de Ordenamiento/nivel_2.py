# Nivel 2 (Junior): Selection Sort (Algoritmo de Selección a Cuchillo)
# Objetivo: Recorrer a ciegas y pescar siempre a la variante más diminuta, y ponerla forzosamente a la izquierda.

def metodo_seleccion_asesina(matriz):
    limite = len(matriz)
    
    # Vamos escaneando paso pasito, imaginando que la parte izquierda desde X hasta tras de ti Ya fue limpiada en el pasado.
    for index_fijo_base in range(limite):
        # 1. Por ahora, de ingenuo tu crees de antemano que el cajón actual en donde te paras es 'El Enano más chiquito'.
        id_menor_del_universo = index_fijo_base
        
        # 2. Caminamos viendo a TODOS los sujetos restates hacia la extrema derecha salvaje inexplorada...
        for evaluador in range(index_fijo_base + 1, limite):
            # Y Si topamos en el abismo un pitufo numérico MÁS y mucho MÁS pequeño de lo que nosotros ingenuamente creíamos...
            if matriz[evaluador] < matriz[id_menor_del_universo]:
                # Actualizamos nuestra coordenada del Pitufo en la brujula de la Cacería
                id_menor_del_universo = evaluador
                
        # 3. Al finalizar toda la caminata de ese bucle oscuro, hemos atrapado indisputablemente al Enano mas enano local.
        # ¿Qué hacemos? Le damos la estocada intercambiatoria SWAP para ponerlo y empujarlo allá lejos al seguro Foso de la Izquierda!
        matriz[index_fijo_base], matriz[id_menor_del_universo] = matriz[id_menor_del_universo], matriz[index_fijo_base]


arreglo_desastre = [88, -2, 45, 13, 0, 7, 5]
print(f"Balanza Inicial Descalabrada: {arreglo_desastre}")

metodo_seleccion_asesina(arreglo_desastre)

print(f"Selección Terminada Quirúrgicamente Selectiva: {arreglo_desastre}")
