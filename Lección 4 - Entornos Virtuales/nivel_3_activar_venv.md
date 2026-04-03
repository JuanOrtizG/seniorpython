# Nivel 3: Activando el Entorno Virtual

*Objetivo: Activar en tu terminal el entorno virtual creado para empezar a operar sobre el asilamiento e instalación local en `pip`.*

**Mucha atención:** El simple hecho de haber creado físicamente la carpeta `venv` en el nivel anterior no significa que tu terminal la esté usando de manera predeterminada. Todavía sigues operando bajo el contexto global expuesto. Necesitas dictarle a tu consola que "entre" y priorice la burbuja virtual local.

### Activación en Terminal

El comando de activación varía dependiendo de qué Sistema Operativo uses:

**[Windows (Powershell o CMD)]**
```bash
.\venv\Scripts\activate
```

**[macOS / Linux]**
```bash
source venv/bin/activate
```

### ¿Cómo verificar que se activó correctamente?
Si tu invocación fue exitosa, el prompt de tu terminal de línea de comandos mutará visualmente y verás el nombre de la carpeta de tu entorno entre paréntesis en el extremo izquierdo. Similar a esto:
`(venv) C:\Usuarios\Juan\Proyecto>`

**A partir de este instante**, si ejecutas algo como `pip install django==1.0`, tu terminal no buscará descargar los binarios globales; los incrustará estrictamente y guardará en las entrañas de la carpeta `venv`. Tu sistema base queda protegido de la afectación.

---

### Desactivar el Entorno
Si deseas concluir tu trabajo en ese entorno y regresar al contexto nativo expuesto de tu computadora u otros proyectos, la terminal soporta un pequeño comando de salida directa:
```bash
deactivate
```
