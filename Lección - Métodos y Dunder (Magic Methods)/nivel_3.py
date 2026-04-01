# Nivel 3 (Semiconsiderado): Intercepciones Físicas Matemáticas (Hackeando Operadores Lógicos como el Signo '+')
# Objetivo: Mutar, intervenir el puente físico de la CPU sobre el signo de operación universal "Suma".

# Normalmente el procesador explota si intentas ciegamente sumar `50 + 'Letras'` o peor, sumar un `Objeto Coche + Objeto Libro`. (TypeError: unsupported operand).
# Pero el Dunder __add__ te permite dictaminar LA BIOLOGÍA y dictar qué demonios sucede si Dos Instancias Tuyas logran chocar al unísono por causa el operador Mas (+).

class PortafolioAcciones:
    def __init__(self, cliente, inversion_dolares):
        self.propietario = cliente
        self.patrimonio_usd = inversion_dolares
        
    def __str__(self):
        return f"Propietario Accionista: {self.propietario} | Balance Activo: ${self.patrimonio_usd}"

    # PROTOCOLO MATEMÁTICO ADITIVO DE CLONACIÓN Y CRUCE
    # "Alguien acaba de utilizar el maldito signo '+' y me lo tiró en mi cara y me arrojó OTRA Entidad encima mío 'other'".
    def __add__(self, instancia_enemiga_other):
        
        # Ojo Clínico Nivel Senior Architec: Evita sumar si el humano imbécil me intentó mezclar y sumar a algo que no me corresponde
        # (Si intentan Sumarme a un Perro O un Coche u otra cosa en vez de a otro Portafolio idéntico, detengo la catástrofe).
        if not isinstance(instancia_enemiga_other, PortafolioAcciones):
            raise TypeError("Catástrofe biológica. Imposible el cruzamiento genético accionario con esta raza extraña inyectada incompatible.")
            
        print("=> [FUSIÓN INICIADA]: ¡El operador Universal (+) Mágico se ha disparado con éxito y estruendo!")
        
        # 1. El dueño será la contatenación nominal de las Firmas Copropietarias.
        fusion_dueños_poderosa = f"{self.propietario} & Socios {instancia_enemiga_other.propietario}"
        
        # 2. El dinero debe ser la sumatoria y acumulo neto corporativo de ambas sedes.
        fusion_inyeccional_plata = self.patrimonio_usd + instancia_enemiga_other.patrimonio_usd
        
        # 3. LO VITAL: NUNCA destruimos a los padres en una suma normal. 
        # Cremos un Bebe, una Nueva Genética "Tercera" que nace a causa del choque matemático Universal devolviéndolo Nuevo! 💥
        return PortafolioAcciones(cliente=fusion_dueños_poderosa, inversion_dolares=fusion_inyeccional_plata)

# ----
empresa_a = PortafolioAcciones("Apple Corps", 50000)
empresa_b = PortafolioAcciones("Disney G.", 90000)

print("--- Fusiones Ocultas en RAM ---")
print(empresa_a)
print(empresa_b)

print("\n... Aplicando el operador maldito (+) Absoluto ...")
# A la vista de un programador principiante externo, ¡El tipo creerá que sumamos variables 'Float' o algo normal!
# Pero en realidad, C-Python capturó el Operador y disparó secretamente nuestra Arquitectura Interna del __add__!!
mega_conglomerado = empresa_a + empresa_b

print("\n--- Resultado Clonación Aditiva ---")
print(mega_conglomerado) # ¡Nació un Bebe Empresa 3 sumada logísticamente con las voluntades alteradas a MÍ placer!
