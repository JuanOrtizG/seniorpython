# Nivel 3 (Semiconsiderado): Implementando una Hash Table a Mano
# Objetivo: Escribir nuestra propia clase simuladora del Dict usando matemática Modular y Arrays primitivos para entrevistas fuertes IT.

class TablaHashManual:
    def __init__(self, tamano_capacidad=10):
        # Creamos una lista llena de NADA (None). Una inmensa bodega física de tamaño 10 espacios físicos en inicio.
        self.tamano_capacidad = tamano_capacidad
        self.contenedor_memoria = [None] * tamano_capacidad
        
    def _funcion_de_hasheo_privada(self, clave_textual):
        """El Core: Convierte el texto gigante a un ÍNDICE SEGURO entre 0 y el Tamaño Máximo."""
        # 1. Obtenemos el número gigante aleatorio real nativo del sistema
        numero_absurdo = hash(clave_textual)
        
        # 2. Operamos con Módulo ('%') para "Truncarlo/Doblarlo" para que sí o sí "quepa" 
        # sin exceder nuestro limite total (Por ej, el 10). (Devuelve el residuo remanente escalar).
        indice_perfecto = numero_absurdo % self.tamano_capacidad
        return indice_perfecto

    def deposito_instantaneo(self, clave_a_guardar, carga_util):
        """Asignación simulando a -> diccionario['llave'] = 'valor' """
        # Hacemos la magia de 1 milisegundo: 
        indice_derivado = self._funcion_de_hasheo_privada(clave_a_guardar)
        print(f"[Sistema] Depositando info en el almacén cajón físico nro: [{indice_derivado}]")
        
        # Guardamos brutal y directo allá en ese cajón (Velocidad Cósmica O(1))
        self.contenedor_memoria[indice_derivado] = carga_util
        
    def recuperar_instantaneo(self, clave_a_buscar):
        # Mismo paso, derivamos la clave
        indice_derivado = self._funcion_de_hasheo_privada(clave_a_buscar)
        print(f"[Sistema] ¡Se ordenó buscar '{clave_a_buscar}'! ... Conduciendo directamente a cajón [{indice_derivado}]")
        return self.contenedor_memoria[indice_derivado]

if __name__ == "__main__":
    banco_de_datos = TablaHashManual(tamano_capacidad=50) # Reservando 50 lugares en la Array.
    
    print("\n--- Inyecciones de Memoria ---")
    banco_de_datos.deposito_instantaneo("Usuario_Admin_Pro", "Contraseña_Secreta_1")
    banco_de_datos.deposito_instantaneo("Cliente_Xz3", "PasswordX")
    
    print("\n--- Extracción O(1) Simulada ---")
    # Nota cómo nunca hubo un bucle recorriendo nada. Fuimos ciegos a por ello
    valor = banco_de_datos.recuperar_instantaneo("Usuario_Admin_Pro")
    print(f"Payload Encontrado Cero-Ciclo: {valor}")

    # RETO DEL BUG (Las infames colisiones del Nivel 4)
    # ¿Qué crees que pasará si casualmente insertas otra Clave distinta que, pura mala suerte de fondo, 
    # la ecuación Modular (`%`) también arroje un resultado numérico repetido al del Admin (ejemplo un Cajón Repetido nro 20)?
    # Respuesta Lógica: Sobrescribirá y borrará los datos viejos. A esto se le llama "Hash Collision".
