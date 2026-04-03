# Nivel 1 (Junior): El Padre Ancestral y El Re-Uso de código heredado (Dry)
# Objetivo: Diseñar una estructura familiar genérica base, un hijo, y observar sus dones por ósmosis.

# El "MOLDE PADRE UNIVERSAL"
class EmpleadoCorpBase:
    def __init__(self, nombre_ingresado, tarifa_hora_dlls):
        self.nombre_fijo = nombre_ingresado
        self.sueldo_dll_hora = tarifa_hora_dlls
        
    def relojear_entrada(self):
        # Esta es la macro-regla, absolutamente todos deben fichar llegada de entrada del país. Unifica en un punto toda la gestión en un solo cambio a futuro.
        print(f"La base Universal certifica: Empleado {self.nombre_fijo} ha timbrado presencialidad base con éxito.")

    def dormir_operaciones(self):
         print(f"El Operativo universal de código de barras {self.nombre_fijo} en sueño absoluto...")


# EL "MOLDE HIJO FÍSICO Y OPERACIONAL" (El Paréntesis Absolvente)
# Aquí ocurre la Matrix: Al poner (EmpleadoCorpBase) conectaste de por vida una cuerda generacional mágica y absorbes absolutamente todas sus capacidades intelectuales. Todo su saber técnico baja a 'DesarrolladorCodeBackend' callada y ciegamente.
class DesarrolladorCodeBackend(EmpleadoCorpBase):
    pass # "Pass" porque ni me molesto en teclear nada, él y yo somos virtual y analógicamente lo mismo, solo mi título es "hijo".


print("--- Prueba Generadora Parental Biológica (La Silla Del Heredero) ---")

# Creamos una instanciación Viva del Hijo (¡Nunca jamás del Padre Abstracto!)
dev_juan_diego = DesarrolladorCodeBackend(nombre_ingresado="Juanito_Hacker_99", tarifa_hora_dlls=65)

# A pesar de no haber metido UNA SOLA letrecita minúscula ni función visible textual dentro del archivo/bloque del 'DesarrolladorCodeBackend',
# la P.O.O resolvió matemáticamente que Juan "Puede, Debe Y Sabe" Dormir operativamente de manera universal hereditaria. 
dev_juan_diego.relojear_entrada()
dev_juan_diego.dormir_operaciones()
