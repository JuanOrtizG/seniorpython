# Nivel 3 (Semiconsiderado): Encapsulamiento Pactado (Privacidad y Criptografía)
# Objetivo: Proteger las entrañas variables directas de un objeto hacia la API Exterior construyendo barreras de entrada "Setters/Getters" al viejo estilo.

# En lenguajes corporativos de los 90 como JAVA, hay palabras 'private', 'public' de forma estricta restrictora para impedir
# que un Usuario "afuera" cambie las vidas enteras del sistema modificando una simple variable por error (ej: saldo = -500).
# Python es para adultos bajo un pacto de honor. No existe la privacidad física violenta bloqueadora real, usamos Sub-Guiones de ADVERTENCIA (Encapsulación Ciega de Pacto).

class PerfilBancario:
    def __init__(self, cliente):
        self.titular_visible = cliente # Es Público abierto (Tiene permisos mundiales para ser trasteada)
        
        # Un simple (1) underscore de inicio significa moralmente que esta variable "Debería ser protegida":
        # Por pacto de honor general mundial, por favor a ti arquitecto Junior, jamas se te ocurra llamarme o imprimirme externamente.
        self._cuenta_nro_interna = "000x12bA_Z"
        
        # Doble underscore init: "Name Mangling" Encriptación real.
        # Esto hace casi imposible manipularla o siquiera imprimirla desde el código libre afuera de la Clase al desfigurarla.
        self.__balance_monetario_secreto = 50.0 

    # Para que las empresas o vistas visuales externas puedan modificar el Saldo (una variable ahora secuestrada fuertemente encriptada por el doble __ ),
    # creamos nosotros las barreras o murciélagos de pasajes (Setters y Getters) permitiéndoles validarse.
    
    def atrapar_informacion_saldo(self) -> str: # GETTER
        """Filtro purificador que si un humano usa, le devolverá un espejismo enmascarado del saldo real sin exponer el tipo"""
        return f"$$ {self.__balance_monetario_secreto} dólares USD"

    def modificar_saldo_extremo_riesgo(self, deposito_aprobado: float): # SETTER
        """Controlador Validador que blinda que nos pasen chanchuyos negativos fraudulentos imposibles en el universo real."""
        if deposito_aprobado < 0:
            print("[Seguridad]: ALERTA DE ROBO NEGATIVO. ABORTANDO CONGELAMIENTOS DE ACCESO CUENTA.")
            return # Mato inserción
        
        self.__balance_monetario_secreto += deposito_aprobado
        print("[Banco CPU]: Efectivo lícito inyectado pulcramente en Bóveda Dunder Oculta.")


usuario1 = PerfilBancario("Marcos")
# usuario1.titular_visible = "Soberano_1" (Legal hacerlo, es publica)

# usuario1.__balance_monetario_secreto = 5555  (FALLARÁ CATASTRÓFICAMENTE CON ERROR, NO ES UBICABLE EN RAM EXTERNA! ESTÁ BLINDADA Y ENCRIPTADA DOBLE GIGANTEMENTE)
# El Name Mangling la destruye por fuera.

print("--- Consultas por Gateways Oficionales (Methods) ---")
print("Visualizando saldo usando el Puente Concedido (Getter Puro):", usuario1.atrapar_informacion_saldo())

usuario1.modificar_saldo_extremo_riesgo(-1000) # Intento Hacker Hack - Será Bloqueado por el Getter de Clase
usuario1.modificar_saldo_extremo_riesgo(200)   # Deposito Valido

# Nota Curiosa Arquitectónica: Para el Nivel 4 reemplazaremos este engorroso código verboso anticuadísimo y clásico Getter de JAVA por
# el brillante poder universal Pythonic de "Las Cintas Property" (Decorador `@property`).
