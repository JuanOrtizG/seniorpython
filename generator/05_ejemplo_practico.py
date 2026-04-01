# 05_ejemplo_practico.py
# Nivel 5: Caso de uso en el mundo real
# 
# Los generadores brillan cuando se procesan archivos de registro (logs),
# bases de datos muy grandes o archivos de millones de líneas.

# Simulamos la lectura de un archivo que podría pesar terabytes
def leer_lineas_archivo_gigante():
    # En la vida real aquí habría un 'with open("claves.txt") as archivo:'
    lineas_ficticias = [
        "123456", "admin", "password123", "qwerty", "hola", "seguridadMAX"
    ]
    for linea in lineas_ficticias:
        print(f"[Simulando lectura del disco duro] Leyendo y emitiendo: {linea}")
        yield linea

# Filtro 1 (solo las muy cortas pasan)
def filtrar_cortas(lineas_generador):
    for contrasena in lineas_generador:
        if len(contrasena) < 6:
            yield contrasena

# Filtro 2 (solo las que contienen números pasan)
def filtrar_con_numeros(lineas_generador):
    for contrasena in lineas_generador:
        # any() revisa si al menos un valor es True (si la letra es un dígito)
        if any(letra.isdigit() for letra in contrasena):
            yield contrasena

print("Iniciando análisis de contraseñas vulnerables...\n")

# Ensamblaje modular e inteligente
fase_lectura = leer_lineas_archivo_gigante()
fase_cortas = filtrar_cortas(fase_lectura)
contrasenas_finales = len(list(filtrar_con_numeros(fase_cortas))) 

# Nota: El uso de list() fuerza al generador a recorrerse por completo en ese mismo instante
print(f"\n¡Análisis completado! Se encontraron {contrasenas_finales} vulnerabilidades críticas.")
