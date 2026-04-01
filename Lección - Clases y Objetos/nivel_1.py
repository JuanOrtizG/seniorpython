# Nivel 1 (Junior): El Molde, El Constructor Inyector y su Primera Instancia
# Objetivo: Extrapolar la filosofía "Procedural" hacia "Orientada a Entes". Crear vida en memoria estructurada.

# A diferencia de variables y funciones con snake_case, por regla general PE8
# los Planes y Clases corporativas deben llamarse con UpperCamelCase (Sin guiones y cada palabra mayúscula)
class IngenieroSoftware:
    
    # --- EL CONSTRUCTOR (__init__) ---
    # Método Dunder invocado secretamente por la nada misma SOLO UNA vez en el microsegundo 
    # en absoluto que un Usuario intenta moldear o construir un empleado nuevo pidiendo esta clase.
    # El 'self' (El yo mismo físico no nacido aun) Siempre debe inyectarse lo primerísimo, de resto la data natural...
    def __init__(self, iny_nombre, iny_tecnologia):
        
        # Le decimos al bebé no-nacido ("Self"): Tu variable inyectada real a partir de hoy (ADN) 
        # será lo que el humano nos pasó como iny_nombre en el parto. Las emparentamos físicamente.
        self.nombre = iny_nombre
        self.tecnologia_magistral = iny_tecnologia
        self.salud = 100 # Puedes inyectarle atributos por defecto sin que te los pidan por parámetros
        
    def verbo_codificar(self):
        # Esta función existe unida únicamente al objeto particular vivo particular.
        print(f">> El ingeniero [ {self.nombre} ] está destrozando el teclado operando salvajemente con: [{self.tecnologia_magistral}]")


print("--- La Maquina de Partos en Operación ---")

# Instanciamos. Es decir, usamos el Plano Absoluto 'IngenieroSoftware' 
# y construimos sobre él depositando la referencia en variables físicas RAM listas para usarse.
dev_alpha = IngenieroSoftware("Julia", "Python/Rust")
dev_omega = IngenieroSoftware("Marcos", "Java Nativo")

print(f"Instancia 1 Pura: {dev_alpha} -> Especialista {dev_alpha.tecnologia_magistral}")

# Invocamos sus Verbos Físicos aislados. (Se llaman Métodos en el argot OOP)
dev_alpha.verbo_codificar()
dev_omega.verbo_codificar()

print(f"\nDisparando enfermedad aislada a Omega... (Reduciendo vida a Marcos)")
# Puedes modificar un Objeto vivo alterando sus valores como una variable normal, 
# Y a la otra instancia Clon paralela Alpha (Julia), evidentemente Ni cosquillas le da porque sus vidas y ADN se dividieron en el parto
dev_omega.salud -= 50

print(f"Salud Julia Alfa: {dev_alpha.salud}  ||  Salud Marc Omeg: {dev_omega.salud}")
