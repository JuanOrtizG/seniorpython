# Nivel 1 (Junior): El Colapso en Producción (Tipado Dinámico Ciego Peligroso)
# Objetivo: Demostrar lo fácil que un equipo novato hunde una empresa por la libertad Asesina logarítmica O(n) del tipado nativo.

# Este código ha vivido 3 meses en el servidor sin errores...
def procesar_salario_mensual_trabajador(salud_descuento, sueldo_bruto):
     
     # La lógica ciega es obvia para tu mente matemática de Creador
     salarial_neto = sueldo_bruto - salud_descuento
     print(f"La transferencia internacional en camino es: ${salarial_neto} Dólares Vivos.")


print("--- 1. Éxito Lícito Ciego (Semanas 1-4) ---")
procesar_salario_mensual_trabajador(50, 1000)

print("\n--- 2. El Apocalipsis Junior (Semana 5) ---")
# Una mañana, el desarrollador Front-End de React (Y tu compañero novato), 
# invoca a ciegas tu función sin leer documentacion. Y te pasa el ID de un trabajador 
# en vez de pasar el sueldo numérico, y lo peor... ¡MANDA LA SALUD COMO STRING PORQUE EL INPUT DE INTERNET ERA STRING HTML!

try:
     # El IDE Visual Studio jamás le marcó un warning ni una línea roja a él!!
     # Porque Python Dinámico acepta TODO como una prostituta de variables base:
     procesar_salario_mensual_trabajador("cincuenta", 1000)
except TypeError as t:
     print(f"\n[CRASHEO TIPO A DESTRUCTOR]: Murió Servidor Operativo en Mitad de Pagos por esto: \n{t}")
     
# MORALEJA: Si desde el principio tu función hubiera exijído con sangre ESTRICTA que le dieran puros Números INT.. Esto C-Python NUNCA lo hubiera permitido nacer!
