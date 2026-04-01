# Nivel 1 (Junior): Embellecimiento Biológico (`__str__` y `__repr__`)
# Objetivo: Evitar la espantosa representación abismal y genérica hexadecimal originada de C nativomente de los Objetos Vivos.

class MonedaDigitalMala:
    def __init__(self, tipo, bolsa):
        self.tipo = tipo
        self.bolsa = bolsa


class MonedaDigitalHermosa:
    def __init__(self, tipo, bolsa):
        self.tipo = tipo
        self.bolsa = bolsa
        
    # --- PROTOCOLO DUNDER DE IMPRESIÓN EXTERNA (PARA USUARIO / FRONTEND) ---
    def __str__(self):
        """Sobrescribe el comportamiento del 'print()' dictándole cómo demonio debe traducirte humanamente."""
        return f"🪙  [{self.tipo.upper()}] => Valor nominal de Bolsa: ${self.bolsa}"

    # --- PROTOCOLO DUNDER DE REPRESENTACIÓN ABSOLUTA (PARA RE-CERO / BACKEND) ---
    def __repr__(self):
        """Sobrescribe el Logger. Lo que un ingeniero debería teclear para recrear o diagnosticar esta clase sin interfaz visual."""
        return f"MonedaDigitalHermosa(tipo='{self.tipo}', bolsa={self.bolsa})"


print("--- El Espanto Visual Base Físico (Sin Magia) ---")

cripto_fea = MonedaDigitalMala("ethereum", 4000)

# ¡ASQUEROSO!: El motor imprime lo que es de verdad... Un simple y tonto puntero hexadecimal de la memoria RAM del procesador físico tu máquina.
# <__main__.MonedaDigitalMala object at 0x000001D4AB456100> (Ilegible e innavegable en un Log).
print(cripto_fea) 

print("\n--- La Belleza del Intercomunicador Mágico Dunder ---")

cripto_arquitectura = MonedaDigitalHermosa("bitcoin", 65000)

# Al hacer print(), Python internamente pregunta: "Oye, ¿Tú clase tiene el Dunder Str modificado o no?". Si lo tiene, delega Mágicamente el control dictatorial.
print("Output Frontal humano:", cripto_arquitectura)

# ¿Cómo sabe uno qué hay detrás con 'repr'? Usando la built-in 'repr()' o tirando el objeto en la consola desnuda interactiva del Terminal REPL.
print("\nOutput Back-End puro logger:", repr(cripto_arquitectura))
