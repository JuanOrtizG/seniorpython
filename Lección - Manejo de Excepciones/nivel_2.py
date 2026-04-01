# Nivel 2 (Junior): Detección Quirúrgica Múltiple (Alias de Errores)
# Objetivo: Atisbar cuál fue el fallo y capturarlo en una variable 'e' en vez de silenciarlos ciegamente.

# Nota Arquitectónica: Un `except:` a ciegas, como en el nivel 1, es una PÉSIMA PRÁCTICA en Producción (Es conocido como Naked Except).
# Te impide saber si conectó mal a la Base, si fue división por cero, o si al compu se le acabó el disco duro. Atrapa TODO.

carpeta = {"archivo_a": "texto", "archivo_b": 100}

try:
    # Operación de Riesgo 1 (Tratar de leer algo que no existe)
    lectura = carpeta["archivo_z"]
    
    # Operación de Riesgo 2
    resultado = 10 / 0
    
# Except Quirúrgico especifico: Solo entra si el error FUE exactamente ese.
# El "as e" captura el mensaje interno del motor en C de Python y te lo entrega.
except KeyError as e:
    print(f"Falla Operativa: Has intentado buscar una clave en el diccionario que no existe. -> Clave faltante: {e}")
    
except ZeroDivisionError as e:
    print(f"Falla Matemática Operacional abortada -> Detalle: {e}")
    
except Exception as e:
    # 'Exception' es el Padre Genérico de los Errores. (Red de seguridad gigante)
    # Se pone SÓLAMENTE al final, por si ningún filtro quirúrgico anterior lo identificó.
    print(f"Falla Inclasificable que botó el sistema: {e}")

print("Los módulos contiguos sobreviven.")
