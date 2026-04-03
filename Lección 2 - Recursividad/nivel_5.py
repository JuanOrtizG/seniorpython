# Nivel 5 (Senior/Architect): Navegando las entrañas del Operating System (OS).
# Objetivo: Extrapolar todo a un caso práctico de la industria: Simular en O(N) la búsqueda inmersa del arbol real de archivos de Windows/Linux.

import os

# Esto es lo que bibliotecas profesionales como `os.walk` o `pathlib` 
# hacen estricta y nativamente por debajo en el lenguaje C.
# Cuando le das a "Buscar archivo" en una carpeta inmensa y empieza a sumergirse entre carpetas, hace recursión neta y dura.

def explorador_recursivo_directorios(ruta_inicial: str, nivel_tabulado: int = 0):
    """
    Función de infiltración y buceo de archivos de OS de profundidad infinita segura.
    """
    # Manejo de Falla Temeraria (Excepciones Try, ¿Recuerdas?)
    try:
        # Explorar físicamente qué demonios hay (Nombres de archivos) en este nivel ciego listándolos de golpe.
        elementos_adentro_en_este_cajon = os.listdir(ruta_inicial)
    except PermissionError:
        print("  " * nivel_tabulado + "[Falla] - (Rechazo de Acceso Permisos OS)")
        return  # Abortamos este brazo recursivo local y morimos devolviendo control a las de más arriba

    # Iterar cada archivo listado del cajón presente
    for nombre_elemento in elementos_adentro_en_este_cajon:
        # Formulate y concatena la ruta completa formal validada del archivo
        ruta_hija_completa = os.path.join(ruta_inicial, nombre_elemento)
        
        # EL CASO DE BIFURCACIÓN DE TOMAS
        if os.path.isdir(ruta_hija_completa):
            # Condición Recursiva A: ¡Oh Dios... Este elemento NO ES UN ARCHIVO, ES OTRA CARPETA CERRADA!
            print("  " * nivel_tabulado + f"📂 Directorio Detectado -> {nombre_elemento}/")
            
            # ¡LA MAGIA EXPLORATORIA! - Congelamos nuestro progreso y mandamos a un clon nuestro más abajo a explorar.
            # Cuando el Clon de abajo termine exhaustivamente todo lo de ahí dentro, el subirá en el ascensor 
            # de regreso y nosotros podremos continuar tranquilos con nuestro propio for aquí arriba.
            explorador_recursivo_directorios(ruta_hija_completa, nivel_tabulado + 1)
            
        else:
            # Caso Base Estaticista: Es un archivo en texto/binario normal. No hace falta bucearlo más adentro y clonarlo.
            print("  " * (nivel_tabulado + 1) + f"📄 ~ {nombre_elemento}")

if __name__ == "__main__":
    print("Iniciando escaneo de Radar por inmersión profunda...\n")
    
    # IMPORTANTE: Busca en la base madre de nuestra actual estructura educacional.
    # Usando tu carpeta actual de prueba como pivote para no asustarte listando tu Disco Local C:!
    ruta_pivote_segura = "." 
    
    explorador_recursivo_directorios(ruta_pivote_segura)
