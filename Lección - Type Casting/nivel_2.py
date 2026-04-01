# Nivel 2 (Junior): Conversiones implícitas (Data Preservation) y Crash
# Objetivo: Ver cómo Python convierte variables implícitamente sin permisos para salvar la precisión en RAM y los límites del Cast ciego.

print("--- Implícito: Mezcla de Decimal y Entero ---")
entero = 5
flotante = 2.5

# Al cruzar matemática de ambos, Python lo "asciende" implícitamente a Decimal (Float).
# ¿El motivo? Prevenir la pérdida de información residual. (Data Loss Prevention)
hibrido = entero + flotante
print(f"Total trasmutado sin órdenes implícitamente: {hibrido}")
print(f"El intérprete selló el tipo como: {type(hibrido)}")

print("\n--- Fallando Críticamente el Casting ---")
basura = "hola_32" 
# Las clases base no logran identificar los dígitos reales aquí...
try:
    int(basura)
except ValueError as error:
    print(f"¡El Sistema colapsó intentando una transmutación forzada! -> TypeError: {error}")
    print("Recuerda siempre limpiar la cadena (`string.strip()`, Regex, etc) antes de pasarla al cast numérico.")
