# Nivel 6: Compartiendo Dependencias (`requirements.txt`)

*Objetivo: Exportar y documentar las librerías externas de tu proyecto para que el resto del equipo sepa exactamente qué instalar y cómo restaurar el entorno que ocultamos en `Git`.*

Si seguimos las reglas estipuladas en el Nivel 5 y le indicamos a Git que omita completamente nuestra carpeta pesada de `venv`, surge un desafío crítico: **¿Cómo sabe nuestro compañero de trabajo o el servidor en producción si debe instalar `Django == 1.0` o `Django == 5.0` u otras miles de librerías vitales necesarias?**

## 1. Congelar dependencias de subida (`pip freeze`)

Una vez que tengas en tu equipo el código corriendo y estés muy seguro de que estás bajo activación profunda en el entorno, tomarás una "foto diagnóstica" a los subpaquetes instalados hasta el momento instanciando por la terminal:

```bash
pip freeze > requirements.txt
```

Esa invocación recorrerá las dependencias reales del `venv` y ensamblará automáticamente en texto la lista métrica exacta estandarizada, dejándola respaldada e incluida a Git como `requirements.txt`:
```text
Django==5.0.3
numpy==1.26.4
pandas==2.2.1
```

## 2. Reconstruyendo el Entorno (Del lado externo/del equipo)

Cuando tu compañero clona la carpeta por primera vez de GitHub localmente en su propio ambiente asimétrico, deberá realizar rutinariamente los siguientes gestos estandarizados en consola:

1. Levantar su propia base física neta (`python -m venv venv`).
2. Activar operativamente el subconjunto  (`.\venv\Scripts\activate` ó `source venv/bin/activate`).
3. Instanciar desde PIP en lugar de listar una a una, la importación de empaquetado textualmente con bandera lector de raíz base O(1):

```bash
pip install -r requirements.txt
```

Con una única declaración tu terminal clonará internamente descargas en el `venv` e instalará a todos los integrantes el mismo nivel de compatibilidad. Esto sanea por completo y garantiza alta estandarización en un ambiente corporativo en desarrollo.
