# Nivel 3 (Semiconsiderado): La Estructura de Control (Else y Finally)
# Objetivo: Flujos donde hay que cerrar la puerta al salir sin importar qué haya pasado en la habitación.

def transferencia_bancaria(fallar: bool):
    print("\n--- Iniciando Transacción HTTP ---")
    try:
        print("[Conexión al Banco] Abriendo canal seguro.")
        
        if fallar:
            # Simulamos que le dimos mal el código pin. Se levanta un error manual crudo.
            # Ojo: Levantar excepciones es el "Lanzar un ladrillo para ver si alguien del Try lo agarra".
            raise ConnectionError("Certificados TLS vencidos o inválidos en servidor remoto.")
            
        print("[Conexión al Banco] Dinero depositado!")
        
    except ConnectionError as e:
         print(f"=> ERROR ATRAPADO: Falló la comunicación ({e})")
         
    else:
        # MAGIA 1 (Else del Try):
        # Esta zona solo reaccionará si el 'try' fluyó perfecto desde el salto inicial sin 
        # detonar absolutament ninguna bomba. Si hubo un error que atrapamos, esto NUNCA se ejecuta.
        print("=> ÉXITO CORROBORADO: Generando PDF comprobante para el usuario. (Bloque Else)")
        
    finally:
        # MAGIA 2 (El Ejecutor Incondicional):
        # Siempre de los siempres se va a ejecutar. Es la aspiradora suprema de cierre.
        # Falló maravillosamente? Se ejecuta. Falló horriblemente y no estuvo atrapado? Se ejecuta antes de explotar.
        print("[Conexión al Banco] Cerrando el Canal de Socket seguro. Limpiando Recursos en RAM. (Bloque Finally)")


# Ensayo de Vuelo #1 (Transacción pulcra y estable)
transferencia_bancaria(fallar=False)

# Ensayo de Vuelo #2 (Colapso inducido y red a destiempo)
transferencia_bancaria(fallar=True)
