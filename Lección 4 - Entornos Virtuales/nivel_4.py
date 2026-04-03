# Nivel 4: Verificación de Entorno Virtual en Ejecución
# Objetivo: Crear un pequeño script preventivo para asegurar que el código local se ejecute únicamente si el entorno virtual ha sido correctamente activado.

import sys

def trampa_blindaje_ejecucion_estricta_venv():
    print("--- Verificando Aislamiento de Ejecución ---")
     
    # En la arquitectura interna del propio módulo de C-Python:
    # `sys.prefix` indica literalmente cuál es el origen del ejecutable de Python activo operando.
    # `sys.base_prefix` devuelve dónde se instaló originalmente el Python base a nivel de Sistema Operativo.
     
    # La lógica subyacente: Si estamos corriendo bajo un entorno virtual aislado correctamente, 
    # la ruta actual (prefix) será estructuralmente distinta a la ruta pura instalada original.
    # Por el contrario, si son idénticas asimétricamente, estamos corriendo de forma global expuestos.
     
    if sys.prefix != sys.base_prefix:
        print("\n[+] Estado Seguro (Entorno Virtual Detectado)")
        print(f"-> Prefix Actual (Venv local): {sys.prefix}")
        print(f"-> Prefix Original Base (OS): {sys.base_prefix}")
        print("=> Todo correcto y verificado. Operando asiladamente dentro de la instancia de nuestro entorno virtual.")
        # Aquí inicia de ser preciso los imports pesados o lógicas críticas
    else:
        print("\n[!] ALERTA CRÍTICA: NO ESTÁS EN UN ENTORNO VIRTUAL LOCAL")
        print("=> El script de diagnóstico detectó que pretendes ejecutar código subyacente bajo la instalación global e impura base de Python.")
        print("=> Debes activar primero el entorno perentoriamente corriendo: 'source venv/bin/activate' o '.\\venv\\Scripts\\activate'")
        sys.exit("ABORTADO DIRECTO: Por precaución el sistema detiene la arquitectura. Riesgo por exposición.")

# Correr Script Falso/Defensor
trampa_blindaje_ejecucion_estricta_venv()
