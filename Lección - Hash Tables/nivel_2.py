# Nivel 2 (Junior): Revelando la Magia Subyacente (`hash()`)
# Objetivo: Entender qué pasa exactamente cada vez que invocas el comando Dictionary[clave] = y abrir su cofre matemático.

# Esta build-in te muestra LO QUE LA COMPUTADORA VE 
# cuando la obligas a lidiar con datos al pasarlos por su 'digestor matemático'.
palabra = "Manzana"
numero_magico = hash(palabra)

print(f"Toda tu vida viviste creyendo que guardabas '{palabra}'.")
print(f"Pero Python la tradujo matemáticamente al entero id: {numero_magico}")
print("Y en ESA posición guardó e incrustó la información dentro de la RAM subyacente de tu PC.\n")

# Notas Críticas de Seguridad Informática
# 1. El Hash siempre da el mismo resultado DURANTE esta misma corrida del programa.
# 2. Si abres Python mañana, "Manzana" generará OTRO número. Se hace por seguridad (Evitar Hacking o Hash Collisions D-DOS)
print("Intentémoslo de de nuevo:")
print(f"Hash de 'Manzana' nuevamente: {hash('Manzana')}") # Dará IDÉNTICO resultado al de arriba

print("\n¿Funciona con algo más que texto?")
# Solo funciona con clases que sean INMUTABLES o congeladas ("Congelado" = Confiable matemáticamente)
print(f"Hash de Tupla Constante (1,2): {hash((1, 2))}")

try:
    print(f"Hash de Lista Variable [1,2]: {hash([1, 2])}")
except TypeError as error:
    print(f"\n=> ¡ERROR ESTRICTO! -> {error}")
    print("=> Los Arrays/Listas son Mutables. Python se NIEGA a procesarlas algorítmicamente")
    print("porque si pudieras cambiar sus elementos mutables tarde o temprano, la matemática cambiaría,")
    print("el número Hash derivado fallaría y ¡perderías la data para siempre en la RAM inmensa! (Memory Leak Masivo).")
