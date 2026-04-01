# Nivel 2 (Junior): Construyendo Nuestra Propia Entidad Iteradora
# Objetivo: Diseñar con OOP Base la Arquitectura Interna del Iterador usando Dunders sagrados.

# Imagina que queremos un Objeto de clase que entregue números desde 1 hasta el Techo, pero que se comporte como iterable a lo bucle For.
class ContadorLimitadoIteradorPuro:
    
    def __init__(self, techo_maximo):
         self.estado_nro_actual_vivo = 1
         self.tope_existencial = techo_maximo
         
    # ==============================================================
    # DUNDER 1 VITAL: EL BAUTIZO. 
    # Todo objeto que presuma iterar, debe tener `__iter__`. Normalmente devuelve simplemente "A sí mismo (Self)" para prometer que actuaremos con honor.
    def __iter__(self):
         return self

    # DUNDER 2 VITAL: EL MECANISMO DE AVANCE Y RECORDATORIO
    # Python lo invocará 100% de veces solitarias cada que el bucle pise el reinicio.
    def __next__(self):
         
         # 1. EVALUAR EL ABANDONO (Caso de Fin del bucle for)
         if self.estado_nro_actual_vivo > self.tope_existencial:
             # Disparamos la bengala C++ Oficial de finalización de datos iterables!
             raise StopIteration
             
         # 2. LOGÍSTICA DE RECURSIÓN PAUSADA
         # Anotamos el valor fijo temporal
         retorno_fijo_esculpido = self.estado_nro_actual_vivo
         
         # SUMAMOS y empujamos internamente en Clandestinidad la variable de estado vivo "A + 1" para que LA PRÓXIMA VEZ no devuelva lo estancado mismo!
         self.estado_nro_actual_vivo += 1
         
         # Despachamos al usuario el valor prometido.
         return retorno_fijo_esculpido
    # ==============================================================


print("--- Objeto Iterable Materializado en Test ---")
iterador_artesanal = ContadorLimitadoIteradorPuro(4)

for nro_sacado_a_mano in iterador_artesanal:
    print("Salida de Entidad Clásica: ", nro_sacado_a_mano)
    
print("El iterador exhaló StopIteration, por eso el bloque se cerró exitoso.")
