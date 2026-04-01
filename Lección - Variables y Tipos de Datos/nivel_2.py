# Nivel 2 (Junior): Formateo Avanzado (F-Strings) y Operaciones
# Objetivo: Manipular variables nativas de la forma más elegante y moderna.

producto = "Teclado Mecánico"
precio_unitario = 45.50
cantidad = 3

# Realizas operaciones matemáticas directamente
total_compra = precio_unitario * cantidad

# 'F-Strings' (Introducido en Python 3.6): 
# Es el estándar absoluto en la industria para interpolar o concatenar variables. 
# Solo pon una 'f' al inicio y abre llaves {}.
mensaje_compra = f"El sistema indica: Has comprado {cantidad} unidades de '{producto}'."
print(mensaje_compra)

# Nota sobre el sub-formateo '.2f': 
# Es un comando interno del f-string que asegura que el número flotante 
# se muestre exactamente con 2 decimales para que se lea como "Dinero".
print(f"El total a pagar asciende a: ${total_compra:.2f} USD")
