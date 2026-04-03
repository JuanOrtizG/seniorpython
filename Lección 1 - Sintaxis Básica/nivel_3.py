# Nivel 3 (Semiconsiderado): PEP 8 y Docstrings
# Objetivo: Aplicar estándares de la industria (Guía PEP 8) y documentar bien.

def calcular_area_circulo(radio):
    """
    Calcula el área de un círculo.
    
    Esta sección delimitada por triple comilla doble es un 'Docstring'.
    Sirve para documentar módulos, clases y funciones de manera formal.
    (Herramientas de terceros pueden extraer estos textos para generar Docs web).
    """
    # PEP 8 sugiere que usemos snake_case para variables (letras_minusculas_con_guion)
    valor_pi = 3.14159
    area_total = valor_pi * (radio ** 2)
    return area_total

# Llamando a nuestra función documentada
area = calcular_area_circulo(radio=5)
print(f"El área resultante es: {area} unidades cuadradas")

# Podemos consultar el docstring desde el código con el "Magic Method" __doc__
base_de_conocimiento = calcular_area_circulo.__doc__
print("\n[Consultando documentación por código]:", base_de_conocimiento)
