# Nivel 3 (Semiconsiderado): Enumerate y bucles Diccionales
# Objetivo: Técnicas formales de iteración en estructuras de datos enriquecidos y control de índices.

equipos_servidores = ["Web_1", "DB_Master", "LoadBalancer"]

print("--- Enumerate: El Indexador Elegante ---")
# Novatos crearían una variable "i = 0" y le sumarían 1 adentro del for.
# Un programador semisenior utiliza "enumerate(iterable, start=1)", que 
# devuelve 2 cosas al mismo tiempo (desempaquetado al vuelo).
for indice, nombre_server in enumerate(equipos_servidores, start=1):
    print(f"Slot del Servidor #{indice} -> Contiene a: {nombre_server}")

print("\n--- Bucle en Diccionarios ---")
configuracion = {
    "ip": "192.168.1.1",
    "puerto": 8080,
    "estado": "UP"
}

# Iterar diccionarios ciegamente solo devuelve las "Claves", por eso
# forzamos '.items()' para extraer la dupla completa.
for clave, valor_config in configuracion.items():
    print(f"Procesando Llave '{clave}' -> Detectado parámetro = {valor_config}")
