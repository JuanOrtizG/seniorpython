# Nivel 1 (Junior): El Poder del Stack (Pila) Primitiva 
# Objetivo: Construir un Stack LIFO nativo entendiendo la manipulación del extremo final de los arrays dinámicos.

# En Python, para la maravilla de todos, la lista estándar `[]` está tan increíblemente optimizada por detrás 
# que funciona a la perfección y a velocidad de la luz como un 'Stack' LIFO `O(1)`, SIEMPRE Y CUANDO la modifiquemos
# exclusivamente desde el LADO DERECHO (Al final).

def simulador_navegador_web():
    # Inicializando nuestro Stack vacío
    historial_stack = []

    print("--- 1. Apilando la Pila (PUSH) ---")
    # 'append()' adjunta un valor al extremo derecho inmediatamente. O(1).
    historial_stack.append("1. www.google.com")
    historial_stack.append("2. www.wikipedia.org/python")
    historial_stack.append("3. www.stackoverflow.com/error-crasheo") 
    
    print(f"Estado del Historial Apilado: {historial_stack}")
    print(f"La pestaña actual activa (Cima de la pila) es: '{historial_stack[-1]}'\n")

    print("--- 2. Desapilando la Pila (POP LIFO) ---")
    # El usuario hace clic en el botón Atrás del navegador.
    # El método 'pop()' sin índices saca de la existencia y retorna la ÚLTIMA PIEZA de la lista O(1).
    pestana_exterminada = historial_stack.pop() 
    
    print(f"El usuario cerró la pestaña: '{pestana_exterminada}'.")
    print(f"Automáticamente fuimos devueltos a la anterior: '{historial_stack[-1]}'")
    print(f"Log Físico restante en RAM: {historial_stack}")

if __name__ == "__main__":
    simulador_navegador_web()
    # Si apelas a `.insert(0, X)` o un `.pop(0)` en un Stack, rompes la regla y conviertes O(1) en el infernal O(n).
