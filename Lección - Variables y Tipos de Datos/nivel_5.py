# Nivel 5 (Senior/Architect): Dataclasses y Gestión de Memoria ('is' vs '==')
# Objetivo: Construir modelos de datos con Dataclasses y entender punteros.

from dataclasses import dataclass
from typing import Optional

# @dataclass (Introducido en Python 3.7) lee las variables de clase y autogenera todo el código
# pesado por debajo (como la función __init__, la función de imprimir 'str' y el ecualizador).
# 'frozen=True' hace que toda la clase sea INMUTABLE. Muy recomendado para flujos de datos puros.
@dataclass(frozen=True)
class UsuarioSistema:
    id_usuario: int
    email: str
    rol: str = "invitado"
    # Optional[str] significa que este campo aceptará texto o simplemente nada (None)
    departamento: Optional[str] = None

def analisis_de_memoria():
    print("\n--- Entendiendo la clave 'is' versus '==' ---")
    lista_a = [1, 2, 3]
    lista_b = [1, 2, 3] # Mismos valores, pero es un objeto distinto ubicado en otra parte de la RAM
    lista_c = lista_a   # Es una REFERENCIA: Apunta y controla exactamente el mismo archivo RAM que 'lista_a'
    
    # '==' compara VALORES LÓGICOS
    print(f"lista_a == lista_b: {lista_a == lista_b} (Tienen la misma información adentró)")
    
    # 'is' compara IDENTIDAD DE MEMORIA (Punteros)
    print(f"lista_a is lista_b: {lista_a is lista_b} (Son dos entidades físicamente separadas en RAM)")
    print(f"lista_a is lista_c: {lista_a is lista_c} (Son y apuntan al Mismo ser en RAM)")
    
    # 🎯 RETO DE REFACTORIZACIÓN SUPERCRÍTICO:
    # Una regla dolorosa de las variables mutables: si pasas una lista por referencia la compartes.
    # Descomenta las dos siguientes líneas y mira cómo 'lista_a' fue infectada por el número 4, 
    # a pesar de que modificamos 'lista_c'.
    
    # lista_c.append(4)
    # print(f"\nAl alterar secretamente C, mira cómo quedó A: {lista_a}")

if __name__ == "__main__":
    admin = UsuarioSistema(id_usuario=99, email="admin@corp.com", rol="admin")
    print(f"Objeto Dataclass modelado limpiamente: {admin}")
    analisis_de_memoria()
