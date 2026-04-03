# Nivel 1 (Junior): Radiografía Interna de un Bucle For Ciego (`iter()` y `next()`)
# Objetivo: Destrozar la máscara de la palabra 'for' y ver el esqueleto base manual.

nombres_pacientes = ["Ana", "Juan", "Pedro"]

print("--- 1. La Vía de Uso Ignorante Diaria ---")
# Todos usamos esto para que la magia suceda y no pensamos ni sabemos cómo hace para no perderse...
for individuo in nombres_pacientes:
    print(f"Bucle Atendido: {individuo}")

print("\n--- 2. Autopsia Inyectable (Detrás de la Magia C-Python) ---")

# ¡LO QUE PYTHON HIZO DE VERDAD!
# 1. Se acercó a la lista y le ordenó violentamente por Built-in: "Oye miserable, engendrame a un OBRERO ITERADOR que sepa navegarte para Yo no trabajar"
obrero_interno_encargado = iter(nombres_pacientes)

print(f"Agente creado Ciego en el Kernel: {obrero_interno_encargado}")

# 2. Una vez instanciado el obrero, el código le GRITA manual y repetidas veces 'Dame el próxiomo!!' (Built in next())
print("-> Solicitud Nex 1:", next(obrero_interno_encargado)) # Entrega a Ana y se pausa
print("-> Solicitud Nex 2:", next(obrero_interno_encargado)) # Su memoria interna recordó a Ana y dio el salto matemático a Juan
print("-> Solicitud Nex 3:", next(obrero_interno_encargado)) # Lo mismo a Pedro.

# ¿Qué pasa si te pasas de listo y exprimes al trabajador en el pozo vacío sin fin?
try:
     # ALERTA DE KERNEL:
     # Al pedir un cuarto salto, el obrero mirará al abismo, no habrá nada, 
     # y tirará a tu cara el inquebrantable Error de Bandera StopIteration.
     next(obrero_interno_encargado)
except StopIteration:
     print("\n[CRASHEO CONTROLADO]: ¡StopIteration! El obrero llegó al bloque final del universo lista y avisó explícitamente el cierre.")

# EN CONCLUSIÓN: El Bucle `for` de Python no es más que un disfraz para atrapar e ignorar el `StopIteration` sin que colapse tu terminal.
