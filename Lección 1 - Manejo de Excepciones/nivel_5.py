# Nivel 5 (Senior/Architect): Clases Customizadas de Excepción para el "Domain"
# Objetivo: Moldear el árbol léxico de excepciones nativas usando Herencia a favor de tu Lógica de Negocio.

# Cuando ya eres muy avanzado y estás construyendo un sistema de Facturación, Ventas, o Criptomonedas,
# los errores 'ValueError' y 'TypeError' nativos de Python se quedan cortos de significado.
# ¡La industria exige Errores Propios del Negocio Heredados de Exception!

class SistemaBancarioError(Exception):
    """Clase Raíz del Dominio Bancario."""
    pass # Solo es un contenedor para jerarquizar. Todo error bancario hijo de ella.

# Errores que le hablan al código claramente.
class FondosInsuficientesError(SistemaBancarioError):
    """Lanzado cuando el balance es inferior al retiro."""
    def __init__(self, cuenta_id: str, balance_actual: float, monto_solicitado: float):
        self.cuenta_id = cuenta_id
        # Construimos el formato detallado interno
        mensaje = f"La Cuenta {cuenta_id} posee ${balance_actual}, pero requería procesar ${monto_solicitado}. Abortado."
        # Enviamos la data armada al Error Maestro nativo subyacente de Python (`super()`)
        super().__init__(mensaje)


def extraer_efectivo(cuenta: str, fondos: float, quiero_retirar: float):
    # La arquitectura dice: Corta y grita alto tu error personalizado si algo es físicamente imposible.
    if quiero_retirar > fondos:
        raise FondosInsuficientesError(cuenta, fondos, quiero_retirar)
    
    print("=> Máquina de cajero entregando billetería...")


if __name__ == "__main__":
    print("--- Operativa en Producción ---")
    
    try:
        # Un ataque o despiste para quitar 50k a uno que tiene 1k
        extraer_efectivo(cuenta="ARG_500A2", fondos=1000, quiero_retirar=50000)
    
    except FondosInsuficientesError as e:
        # ATENCIÓN: Solo atrapo este error específico de mi sistema. Sé exactamente de qué habla.
        print(f"\n[ALERTA LOGS INTERNOS - DOMINIO FALLIDO]")
        print(f"Traza detallada a DB: {e}")
        print(f"Notificando al mail del usuario de la cuenta: {e.cuenta_id} inmediatamente sobre fraude.")
