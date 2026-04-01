# Nivel 5 (Senior/Architect): La Pasmosa Píldora del Olvido y El Rescate a tiempo del `@wraps` Subyacente
# Objetivo: Extirpar e impedir el aterrador defecto crónico subyacente de la "Pérdida De Identidad Metadata" (Docstrings y __names__) causada por la envoltura violenta de Python en las esferas Decoradoras Nativas.

from functools import wraps

# En los sub-niveles pasados no te lo dije, pero acababas de crear un Desastre para los Ingenieros en el Proyecto Corporativo del JIRA.
# Al envolver una función a base de Decorador Gusano_Wrapper Puro,
# la función original es TRAGADA para toda la existencia. A vista de Python Global e Inteligencia de PyCharm o VSCode,
# tu función original desapareció del mapa. ¡Si intentas leerle el nombre O leerle el Docstrings de ayuda 'Help()' te tirará el sucio nombre y nombre asqueroso del 'def gusano_internO()' y su basura de Docstring Interno de mi decorador!.
# ES UNA IDENTIFICACIÓN FALSA CATÁSTROFE! Tu código perdió todo reflejo de la ayuda real que le programaste al programador compañero.

def rastreador_logger_decorativo(func):
    
    # LA PÍLDORA SALVADORA (Usamos un decorador nativo Standard de Python Para Decorar Y SALVAR a nuestro propio Gusano Interno Subyacente! Locura C++):
    # Esto 'Copia y Pega mágicamente todo e inmaculadamente todo' el Nombre (.__name__), La Ayuda (.__doc__), y Atributos Vivos del Original del esclavo (func), y se la estampa en la frente disfrazándolo a placer al putifero Gusano para que se sienta Ciego Al programador desde afuera inmaculado en espejismo real!
    @wraps(func)
    def el_digno_wrapper(*args, **kwargs):
         print(f"[Interceptando Logging] Activando => '{func.__name__}'")
         return func(*args, **kwargs)
         
    return el_digno_wrapper


# ---
@rastreador_logger_decorativo
def suma_numeros_pesados(b_cifra1, b_cifra2):
    """
    [DOCUMENTACIÓN OFICIAL]: Operación aditiva compleja matemática que transcurre dos cifras 
    hacia la colisión central C++ generando el resultante absoluto combinario float de sumatoria.
    """
    return b_cifra1 + b_cifra2

# -----------------
print("--- Extracción de Atributos Crudos Ocultos Metadatos Ciegos ---")

print("1. Acceso del Nombre Oficial de la Función Activa Local (Debería ser 'suma_..'):")
print(f"=> [{suma_numeros_pesados.__name__}]\n")

print("2. Acceso Oficial y Dictado del Archivo de Ayuda Intelectual Docstring Nativo Empotrado en la Memoria Ram Vital de Funcion Asilada:")
print(f"=> {suma_numeros_pesados.__doc__}")

# Sin `@wraps`, la salida hubiera sido espantosa dictaminalmente letro que: Nombre: `el_digno_wrapper` en vez de Suma_.
# Y de Documentación Textual de Help para el chico pobre del equipo habría recibido: `None` o " ". (Perdiendo tu inmensa tesis de 3 parrafos de arriba para siempre!).
