# Nivel 3 (Semiconsiderado): Truthiness (Veracidad Implícita Elegante)
# Objetivo: Descubrir el "Pythonic Way" deshaciéndonos de comparaciones literales feas contra cero o listas vacías.

# --- Modo Novato (Mala Práctica) ---
# if len(lista_usuarios) > 0:
# if saldo_dinero != 0.0:

# --- Modo Pythonic (Veracidad Implícita) ---
usuarios_registrados = ["Administrador", "Guest"]
archivos_pendientes_subida = []  # Lista vacía se asume silenciosamente como "Falso"
saldo_bancario = 0.0             # El número cero se asume como "Falso"
nombre_ingresado = ""            # Cadena sin caracteres es "Falso"

print("--- Auditoría de Estado ---")

# Python revisa instantáneamente si la lista 'tiene contenido'.
if usuarios_registrados:
    print("Servidor activo con usuarios presentes.")

# Usar 'not' invierte el Falso implicíto y nos permite preguntar de forma bellísima.
if not archivos_pendientes_subida:
    print("Excelente, no hay archivos haciendo cola en el servidor.")

if not saldo_bancario:
    print("Alerta Crítica: Tu cuenta registra insolvencia monetaria ($0.0).")

if not nombre_ingresado:
    print("Error de Formulario: El campo Nombre no puede quedar en blanco.")
