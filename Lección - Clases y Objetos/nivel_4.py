# Nivel 4 (Advanced): El @property Mágico Pythonic (Setter Clandestinos)
# Objetivo: Construir robustez corporativa de seguridad (Java), pero manteniendo un código exterior elegante, falso e increíblemente limpio y minimalista.

print("--- El Sistema Properties ---")

# Para cualquier externo que consuma nuestro código sin ver qué hay detrás, parecerá infinitamente 
# que estamos manipulando una asquerosa variable pública tonta, pero lo que él no sabe es 
# que su computadora estará cayendo veloz y directamente engañada ejecutando Funciones Físicas Robustas Defensivas y complejas (Métodos).

class SensorTermicoCorporativo:
    def __init__(self, grado_base_inseguro):
        # Usamos el UnderScore protector para aislarla de todo el reino global moralmente
        self._temperatura_kernel = grado_base_inseguro 

    # MAGIA GETTER DESTRUCTORA (El @property es un Interventor Clandestino Frontal)
    @property
    def acceso_grado_calor(self):
        """Si afuera del sistema ponen 'Sensor.acceso_grado_calor', ejecutaremos código sin que usen paréntesis de función, como si fuera variable tonta y pura."""
        print("[Log API]: Se ha audituado un espionaje de lectura del sensor calorífico de Kernel nivel...")
        return self._temperatura_kernel

    # MAGIA SETTER DESTRUCTORA (Clandestinidad Total Invasora)
    # Se debe poner el exacto mismo Method Name de Arriba .setter as inyección Decorada vitalista.
    @acceso_grado_calor.setter 
    def acceso_grado_calor(self, inyeccion_num_usuario):
        print(f"[Log API]: Intentando someter reescritura de temperatura Kernel a: [{inyeccion_num_usuario}°]. Evaluando seguridades algorítmicas internas clandestinamente...")
        if inyeccion_num_usuario < -273:
             raise ValueError("Imposibilidad Física Terrenal Detectada (Cero Absoluto Inmenso roto).")
        
        self._temperatura_kernel = inyeccion_num_usuario
        print("[Log API]: Cambio avalado, perpetrado al núcleo de datos con estricto éxito.")


core_nuclear = SensorTermicoCorporativo(15)

# Ojo Crítico, Fíjate que el Junior asume ciegamente que modifica una variable normal nativa '12'. ¡Sin Parentesis '()'!.
# Pero ese '12' será devorado por el decorador Clandestino, auditará su alma al completo, imprimirá Log Api de fondo y se aseguraremos de si se avala o quema.
core_nuclear.acceso_grado_calor = 12

print(f"\nExtracción de datos post-auditoria: {core_nuclear.acceso_grado_calor}°")

# core_nuclear.acceso_grado_calor = -500.0 (Va a disparar ValueError violento y frenará Hacker-crítical el flujo total del servidor bloqueando Inserción Ilegible)
