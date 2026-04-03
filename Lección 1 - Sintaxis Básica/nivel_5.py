# Nivel 5 (Senior/Architect): Código "Pythonic", Aserciones y Filosofía
# Objetivo: Comprender el uso pragmático de 'pass', 'NotImplementedError', 'assert',
# y apreciar de The Zen of Python.

# 1. Al importar 'this', Python imprimirá el famoso "Zen de Python"
# Son los mandamientos filosóficos del diseño de la sintaxis del lenguaje.
import this 

class ControladorRed:
    """
    Clase base estructurada. Un arquitecto deja esto listo para que los
    desarrolladores Juniors lo utilicen y sobreescriban más adelante.
    """
    def conectar(self) -> bool:
        """
        Lanzar NotImplementedError es una práctica robusta para obligar
        a otras partes del sistema a desarrollar (sobrescribir) este método.
        No uses `pass` aquí, porque `pass` no devuelve advertencias!
        """
        raise NotImplementedError("Falta implementar la conexión de red específica.")

class ControladorWifi(ControladorRed):
    def testear_hardware(self):
        # Cuando abres un bloque de función pero aún no escribes su lógica, 
        # Python arrojaría error de indentación por estar vacío.
        # Aquí entra 'pass': Es un marcador nulo válido en sintaxis.
        pass
        
    def conectar(self) -> bool:
        print("\n[WIFI]: Conectando a punto de acceso inalámbrico...")
        return True

def inicializar_dispositivo(controlador: ControladorRed) -> None:
    # 2. Testing pragmático en bloque: 'assert'
    # Solo evalúa en desarrollo. Si es Falso, explota el programa avisando del error.
    # Ayuda inmensamente con el debugging estructural.
    assert isinstance(controlador, ControladorRed), "El módulo asignado no es un controlador de Red válido"
    controlador.conectar()

if __name__ == "__main__":
    wifi = ControladorWifi()
    inicializar_dispositivo(wifi)
    
    # 🎯 RETO DE REFACTORIZACIÓN (Pruébalo tú mismo):
    # Descomenta la siguiente línea y observa cómo nuestro 'assert' detiene la ejecución 
    # proactivamente antes de causar un problema mayor en 'conectar()':
    # 
    # inicializar_dispositivo("Hola esto no es un controlador")
