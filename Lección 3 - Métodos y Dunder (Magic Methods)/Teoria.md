# 📚 Módulo: Métodos Mágicos y Dunders (Double Underscores)

## El Protocolo Oculto de CPython
Posiblemente, ya has notado que hay funciones extravagantes envueltas en misteriosos doble-guiones bajos como `__init__`. A esta nomenclatura se le apoda en la comunidad Python como **"Dunders"** (contracción verbal inglesa de *Double Underscores*).

No son simples funciones, son los **"Protocolos de Dios"** del Kernel C-Python.
Te permiten otorgarle destrezas y propiedades *nativas y puras* del lenguaje a tus miserables clases recién inventadas por ti. Haciéndolas comportarse idénticamente a como se comporta un Número, un String, o una Lista fabricada por los creadores de Python. Así dotando al sistema global de un polimorfismo supremo.

### Los Reyes del Protocolo del Submundo
1. **Los Dunders de Ciclo de Vida Espacial:** 
   - `__init__` (El grito genésico de Nacimiento e inicialización).
   - `__del__` (El grito de Muerte invocado secretamente por el OS justo antes de que el Garabage Collector de la RAM barra y fusile tu Objeto para hacer espacio).
   
2. **Los Dunders de Representación Visual Frontal:**
   - `__str__` (Dicta cómo la P.O.O debe "Mapear un String" si un humano te intenta imprimir con 'print()').
   - `__repr__` (Dicta cómo el servidor debe 'Tirar error o mostrar el sistema informático' en crudo para que otros ingenieros debuggeen).
   
3. **Los Dunders de Operador Matemático Alterativo:** 
   - `__add__` (Te permite usar, hackear matemáticamente y sobreescribir el signo Nativo de suma `+` para sumar 2 Elementos irreales creados por ti). 
   - `__sub__` (`-`), `__mul__` (`*`), `__truediv__` (`/`).

4. **Los Dunders Comparadores Absolutos:** 
   - `__eq__` (Restaura la lógica del operador Igualdad Suprema `==`). 
   - `__gt__` (Greater Than `>`).
   - `__lt__` (Less Than `<`).
