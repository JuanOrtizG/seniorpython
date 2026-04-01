# Nivel 2 (Junior): Invocando al Robot Descargador por Consola (`pip install`)

*Objetivo: Romper la barrera del PC y dotar de librerías extrañas mundiales nuestro Windows usando comandos.*

## Comando de Extracción Simple

Para descargar paquetes de internet de PyPI, **NO escribes comandos dentro de archivos de Python como este**. Debes literalmente abrir la horrible pantalla negra / Consola "Terminal cmd" o "PowerShell" de tu computadora y dictar a voz alzada:

```bash
# Formato: pip install [nombre_misterioso_paquete]
pip install requests
```

Al apretar "Enter", la consola arrojará mucha basura técnica blanca y verde (Logs) y una barra de porcentaje simulando una descarga de Videojuego. Felicidades, ¡Acabas de instalar para siempre código extra-nativo y alienígena de otro programador adentro de tu PC!

## Instalación de Versiones Estrictas y Fijas (Senior)

A veces, la versión de un paquete `2.0` de hoy borra el código que usabas de la vieja de ayer `1.1` y la compañía entra en quiebra porque el software crasheó espantosamente al actualizar sin querer. Para "amarrar versiones" e inmovilizarlas, en la Terminal debes usar dobles iguales a sangre `==`:

```bash
# ¡PROHIBIDO INSTALAR LA ULTIMA ÚLTIMISIMA UPDATE ROTA! 
# Exijo inmaculadamente descargar la versión 2.21 que mi compañía usó en el 2019:
pip install requests==2.21.0
```

## Removiendo la Basura

Si la librería ajena resulta ser código horrendo, no la borras en carpetitas con el 'Click-Derecho Borrar' de tu Ratón Windows... eso podría dejar el registro informático RAM dañado. Lo matas por terminal ordenando al sirviente `pip`:

```bash
pip uninstall requests
```
