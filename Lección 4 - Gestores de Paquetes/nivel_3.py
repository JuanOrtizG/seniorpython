# Nivel 3 (Semiconsiderado): Usando tu Recién Instalado Paquete (Requests) en Acción Real.
# Objetivo: Aprovechar que ya abriste el Terminal e instalaste `requests` para hackear levemente los Servidores GITHUB.

# ⚠️ SI INTENTAS CORRER ESTE ARCHIVO SIN HABER HECHO `pip install requests` EN CONSOLA, RECIBIRÁS UN ERROR "ModuleNotFoundError" FULMINANTE!

try:
     import requests 
except ImportError:
     print("[ERROR FATAL MÍSTICO]: La librería Requests no existe en tu computadora física. No ejecutaste la consola PIP previamente. Abortando Archivo.")
     exit()

# Si cruzamos la validación del Try-Except, ¡Es que pip hizo su trabajo hermoso ayer y trajo este Mega-Motor de otro humano!
# Vamos a extraer usando GET el perfil oculto público de JSON (Información cruda sin interfaz visual) de la cuenta global de GITHUB de un usuario al azar:

nombre_hacker_buscar = "octocat"
url_api_secreta = f"https://api.github.com/users/{nombre_hacker_buscar}"

print(f"--- 1. Lanzando misil de Hakeo GET hacia: {url_api_secreta} ---")
# Requests envía el ping a otro país y se devuelve el paquete JSON con la base de datos real Oculta!
respuesta_remota = requests.get(url_api_secreta)

print(f"\n[Resultado Servidor Cifrado]: Código Status {respuesta_remota.status_code}") # 200 Indica un rotundo Éxito de Hacking de red

if respuesta_remota.status_code == 200:
    diccionario_respuesta_puro = respuesta_remota.json() # Magia del humano desarrollador de requests que nos regaló la conversión JSON instantanea O(1)!
    
    print("\n📦 Paquete de Red Interceptado Mágicamente (Gracias a PIP):")
    print("Nombre Público Desvelado:", diccionario_respuesta_puro.get('name'))
    print("Compañía Alojada:", diccionario_respuesta_puro.get('company'))
    print("Cantidad inmensa de seguidores:", diccionario_respuesta_puro.get('followers'))
    
# LOGRO DESBLOQUEADO: Dejaste de hacer programitas que corren y mueren solos aburridos en tu LocalHost y acabas de golpear la red Mundial WEB usando código de CeroEsfuerzo extraído mágicamente de PyPI. El primer paso al Junior Real.
