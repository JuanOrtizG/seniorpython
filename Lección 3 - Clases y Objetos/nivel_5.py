# Nivel 5 (Senior/Architect): Métodos Estáticos (Static) y de Clase Pura (Class Method) Fabricantes Fijos (Design Patterns)
# Objetivo: Diseñar Fábricas Autoproclamadas Universales y herramientas Sueltas Utilitarias rompiendo el esquema Instanciado y apegándonos a MOLDES.

class OperativaFactoryDate:
    """Clase Utilidad Absoluta, NO requiere jamás estar viva en Instancia Material RAM."""
    
    version_framework = "3.1.2_b"
    
    def __init__(self, fecha):
        self.fecha_aislada = fecha # ADN 
        
    def leer_adn(self):
        print(f"Yo como instancia nacida reporto nacimiento en {self.fecha_aislada}")

    # ===== @classmethod ======
    # El Design Pattern Universalmente conocido en Entrevistas de FANG como "El Factory Method". 
    # Obliga a Inyectar a nivel estructural el (Molde_De_La_Clase entero 'cls') a la funcion, No se inyectará jamas la vida singularizada Self).
    # Se usa para Fabricar Hijuelos de Formas Diversas y Atajos. (Ejemplo pandas lee por Csv, Datatime.fromtimestamp(), etc)
    @classmethod
    def creador_magico_desde_formato_europeo(cls, string_europeo: str):
        # Formato recibido: "15/12/2023"
        print(f"[Arquitectura Creadora Global {cls.version_framework}]: Desensamblando y mutando...")
        particiones = string_europeo.split("/") 
        armado_norteamericano = f"{particiones[2]}-{particiones[1]}-{particiones[0]}"
        
        # Ojo: Invocamos inyeccionalísimamente la llamada genésis desde adentro y devolvemos la Insta VIVA en RAM! (cls es el "OperativaFactoryDate")
        return cls(armado_norteamericano)
        
    # ===== @staticmethod ======
    # No inyecta ni sabe nada ni le interesa (Molde-Clase 'cls') NI TAMPOCO inyecta ni sabe y mucho menos le interesa (Self vida). 
    # Es un parásito huérfano y sordo viviendo por pura conveniencia y orden jerárquico literario en el código.
    # Ayuda a englobar utilidades relacionales sin molestar ni corromper RAM base.
    @staticmethod
    def validar_es_fin_de_semana_limpio(dia_texto):
        return dia_texto.lower() in ["sábado", "sabado", "domingo"]


# USO PRÁCTICO
print("--- 1. @classmethod Trabajando el Molde Genuino Abstracto ---")
# ¿Notaste como NUNCA lo instancié en ningún momento pero el código lo digirió y formó al recién nacido de paso devolviéndolo en Vida?. 
# Es un constructor asimétrico e interactivo secundario perfecto.
objeto_bebe_factory_nacido_por_formato = OperativaFactoryDate.creador_magico_desde_formato_europeo("30/01/2025")
objeto_bebe_factory_nacido_por_formato.leer_adn()

print("\n--- 2. @staticmethod Utilidades Mágicas Relacionadas al Plano Molde ---")
# De nuevo, NUNCA CREAMOS Vida Ram. Ocupamos la clase matriz OperativaFactory solo como Caja Intelectual Teórica Global.
es_finde = OperativaFactoryDate.validar_es_fin_de_semana_limpio("Viernes")
print(f"Resultancia Estática de Utilerías Huérfanas Ocultas: ¿Es 'Viernes' un finde válido? {es_finde}")
