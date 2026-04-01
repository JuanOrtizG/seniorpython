# Nivel 4 (Advanced): Anotaciones de Tipo (Type Hints) Modernas
# Objetivo: Documentar intenciones de diseño y detectar errores lógicos mediante tipos.

# En la vida real (código Enterprise), necesitamos saber exactamente qué entra y qué sale de una función.
# Los 'Type Hints' en las llamadas (ej. ': list[float]') no previenen la ejecución si pasas un String, 
# pero hacen que el editor de código y analizadores como 'mypy' lancen alarmas rojas en el IDE.

def procesar_calificaciones(notas: list[float], multiplicador: float = 1.0) -> list[float]:
    """Toma una lista de números con decimales y retorna una nueva ajustada."""
    notas_finales = [] # Listas vacías siempre inician con corchetes
    
    for nota in notas:
        resultado = nota * multiplicador
        notas_finales.append(resultado)
        
    return notas_finales

if __name__ == "__main__":
    # Declarando variable con tipado explícito (es lo mismo que `mis_notas = ...`)
    mis_notas: list[float] = [7.5, 8.0, 9.2]
    
    # El editor inteligente ya sabe que 'procesadas' será estrictamente una list[float]
    procesadas = procesar_calificaciones(mis_notas, multiplicador=1.1)
    
    print(f"Notas originales en el backend: {mis_notas}")
    print(f"Notas procesadas y ponderadas: {procesadas}")
