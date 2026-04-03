# Nivel 3 (Semiconsiderado): Funciones Anónimas (Lambdas) y Built-ins Superiores
# Objetivo: Utilizar micro-funciones descartables en conjunto con métodos nativos (Map, Filter).

print("--- 1. Lambda Functions ---")
# Una lambda es una función comprimida y sin nombre.
# Estructura: 'lambda parametros: retorno'
# Ojo: Solo se recomiendan para funciones que requieran obligatoriamente UNA SOLA LÍNEA de lógica de resolución.

multiplicar_express = lambda x, y: x * y
print(f"Resultado lambda express: {multiplicar_express(5, 4)}")


print("\n--- 2. Función nativa: map() ---")
# 'map' toma una función, toma una lista, y APLICA la función renglón por renglón a toda la lista de un solo latigazo.
precios_crudos = [100, 200, 50]

# En vez de un tedioso "for loop", Mapeamos la lista y a cada precio le sumamos el impuesto del 20% mediante una lambda.
# (Nota: Se le hace lista al final porque map devuelve un Generador súper eficiente de memoria)
precios_iva = list(map(lambda p: p * 1.20, precios_crudos))
print(f"Precios originales: {precios_crudos}")
print(f"Base de datos alterada con IVA: {precios_iva}")


print("\n--- 3. Función nativa: filter() ---")
# 'filter' purga todos aquellos elementos donde la función devuelva 'Falso'.
nombres = ["juan", "maria", "josephine", "pax"]
# Filtramos conservando únicamente aquellos cuyos nombres tengan más de 4 letras.
nombres_largos = list(filter(lambda nombre: len(nombre) > 4, nombres))
print(f"Nombres filtrados (solo extensos): {nombres_largos}")
