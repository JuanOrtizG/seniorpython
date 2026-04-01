# Nivel 5 (Senior/Architect): Structural Pattern Matching (Mecánica match/case)
# Objetivo: Usar la estructura vanguardista de Python 3.10+ para barrer con if/elif excesivos
# y extraer datos desde adentro directo de la capa estructural.

from typing import Union

def motor_procesamiento_central(directiva: Union[str, list]):
    """
    Analizador top-tier de comandos usando Structural Pattern Matching.
    Esto revoluciona cómo controlamos la información.
    """
    print(f"\n[RX] Analizando flujo entrante: {directiva}")
    
    # 'match' intercepta el objeto dictando las ramificaciones de forma quirúrgica.
    match directiva:
        case "iniciar":
            print("=> Secuencia de arranque del motor local procediendo...")
            
        # Podemos usar | dentro del case para aglomerar lógicas hermanas (esto no se puede hacer en 'if' tradicionales tan fácil)
        case "detener" | "apagar":
            print("=> Cortando alimentación y extinguiendo procesos.")
            
        # Y Aquí brilla: PATTERN MATCHING DESEMPAQUETADOR
        # Python detecta la forma. Si lo que entró es una "Lista", y su primer elemento es "reiniciar",
        # entonces mágicamente absorbe el segundo elemento, sea cual sea, y lo nombra como la variable local 'ms'.
        case ["reiniciar", tiempo_ms]: 
            print(f"=> Advertencia: Disparando reinicio programado en {tiempo_ms} milisegundos...")
            
        case _:
            # El '_' (guion bajo) es la red de fondo (Wildcard). Si nada del árbol estructural coincidió,
            # el código choca contra esto dictando que está fuera de jurisdicción.
            print("=> Error Estructural: Directiva corrupta o no mapeada en el sistema.")

if __name__ == "__main__":
    print("---- Consola de Operaciones de Alto Nivel ----")
    motor_procesamiento_central("iniciar")
    motor_procesamiento_central("apagar")
    motor_procesamiento_central(["reiniciar", 500]) # Aquí es cuando Python "saca" el 500 y lo utiliza limpiamente
    
    # 🎯 RETO Y CASO FALLIDO DE REFACTORIZACIÓN
    motor_procesamiento_central("jugar_videojuegos")
