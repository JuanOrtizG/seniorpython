# Nivel 1 (Junior): El cinturón de seguridad básico (Try/Except)
# Objetivo: Evitar que el sistema colapse completamente ante un caso no ideal.

print("--- Ejecutando motor de cálculos ---")

# Código Temerario (Peligroso):
# Si hacemos 'print(10 / 0)', el código entero crashea horriblemente (ZeroDivisionError)
# y ninguna línea inferior jamás se ejecutaría. Los servidores caerían.

try:
    # Python "intentará" operar esta región altamente inflamable
    resultado = 10 / 0
    print(resultado)
except:
    # Si ADENTRO del bloque 'try' CUALQUIER error fue detectado,
    # el programa no crashea, solo aborta ese bloque abortivo y cae aquí graciosamente.
    print("[Error Crítico Silenciado]: Se intentó una división matemática contra cero absoluto.")

# Al no haber crasheado el sistema (fue "Atrapado"), la vida del programa sigue:
print("=> La base de datos y la vista principal del usuario siguen 100% funcionales tras la falla.")
