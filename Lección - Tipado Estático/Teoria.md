# 📚 Módulo: Tipado Estático Moderno (Type Hints y Mypy)

## El Defecto Asesino del Pato Ciego (Duck Typing)
Python es, por base de concepción, un lenguaje **Dinámicamente Tipado** (A.K.A *Duck Typing*). El lema dice: "Si camina como pato y grazna como pato, entonces es un pato". 

Esto significa que a Python no le importan las variables. Tú puedes crear una variable `edad = 25` (Entero Numérico), y literal 2 líneas después sobrescribirla con `edad = "Veinte"` (String Texto Mágico) y a python le dará exactamente lo mismo... Hasta que en la línea 12,500 intentas hacer: `edad + 5` ¡Y TODO EL SERVIDOR EXPLOTA FRAGMENTADO porque un texto no suma a un entero en Runtime Asesino Ocular!

Lenguajes FANG absolutos robustos como Java, C++ o Rust NO permiten esto. Si la variable nace Entero, MUERE como Entero limitante, y si un idiota asimila un texto en ella en Visual Studio... ¡El Visual Studio GRITA EN ROJO SANGRE y bloquea el botón de compilar inmaculado de base!

### La Salvación: Type Hints de Python Moderno (PEP 484)
Desde el 2015, Python entendió que las Big Tech (Amazon, Google) lo iban a abandonar por no ser seguro. Así que crearon los **Type Hints**.
No cambian ni aceleran ni rompen el rendimiento dinámico, siguen siendo "Solo Sugerencias Fantasmas", peeero:

1. Dotan a tu VSCode/PyCharm del Superpoder de Autorrelleno predictivo O(1) inmensamente Perfecto ciego (Porque el Editor Ocular ya SABE qué adentro tuyo Viven).
2. Te permiten usar la Herramienta Mítica `Mypy` y forzar estricto a que Python actué como lenguaje Estático bloqueando a muerte C+.
