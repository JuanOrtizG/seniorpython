# Nivel 4 (Advanced): Levantar Excepciones Nativas (Design by Contract - Fail Fast)
# Objetivo: Abrazar el "Fail Fast". Matar el programa tú mismo mediante `raise` si el usuario no cumple el contrato.

# En la ingeniería de software, a veces ES BUENO que un programa crashee y vuele por los aires lo 
# antes que sea posible ("Fail Fast", o Falla Rápido). Si un sistema consume algo dañado y nosotros intentamos
# silenciarlo con un `except` genérico, es como manejar un avión con el motor en llamas ignorando las alarmas.

def registrar_edad_empleado(edad: int):
    # En vez de "manejar" a chicos locos, levantamos (raise) un muro de fuego 
    # deteniendo por completo el compilador. Inyectamos a Python el ValueError y forzamos el fallo estructural.
    if type(edad) is not int:
        raise TypeError(f"Contrato violado: Se esperaba integer y obtuvimos {type(edad)}")
        
    if edad < 18 or edad > 65:
         # Esto cortará tu sistema e imprimirá trazabilidad completa (Traceback) 
         # a los analistas (o detendrá todo en el Testing).
         raise ValueError(f"Directiva Comercial violada: Edad {edad} no está en Rango (18-65).")
         
    print(f"Personal Registrado en base: Operario Edad [{edad}]")


print("--- Prueba Contractual #1: Éxito ---")
registrar_edad_empleado(30)

print("\n--- Prueba Contractual #2: Choque (Comenta y descomenta) ---")
try:
    # Esto violará el TypeError o ValueError, lo cachamos aquí o dejamos que queme el programa principal
    registrar_edad_empleado(-5)
except Exception as error_personalizado:
    print(f"Bloque de fuego activado: La función detuvo su existencia: {error_personalizado}")
