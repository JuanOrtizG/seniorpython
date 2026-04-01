# 📚 Módulo: Decoradores Funcionales (`@`)

## Envolviendo Regalos (La Magia del Wrapper en Python)
Un Decorador es probablemente la característica visual y la "Sintaxis-Candy" ("*Syntactic Sugar*") más famosa y elegante del código moderno y profesional en el mundo de Python (Django, FastAPI, Flask).
No es magia sobrenatural, conceptualmente por detrás de bambalinas computacionales no es más que **una "Sutil Función Mayor" que engulle o "Traga" a "Una Función Normal Menor" en su panza de parámetros.**

La Función Mayor envuelve a nuestra víctima asfixiándola con capas cebolla, pudiendo ejecutar validaciones sucias o limpiezas extremas de seguridad **ANTES** de permitirle fluir y desencadenar su propio código real. Y también puede alterar matemáticamente su resultado **DESPUÉS** de finalizado el flujo, antes de devolverte la información en la consola. Todo de forma clandestina invisible.

### Los Superpoderes Arquitectónicos Implicados
1. **La Condición de las First-Class Functions:** Como en el universo Python "Absolutamente todo es un trágico Objeto material RAM", las variables y las funciones CÓDIGO también lo son. Por ende, como a una variable texto, yo puedo literal inyectarte un Función VIVA completa adentro del parámetro libre de otra función ajena asilada de ella misma. A esto se le atribuye la creación mágica.
2. **El Píldorazo del Atajo Simbólico `@`:** En los albores de Python, uno tenía que escribir la verbosa e incomprensible forma `funcion_mia_pura = maquina_sucia_envolvedora(funcion_mia_pura)` cada vez de por vida para asfixiarla y re-encadenarla. Después Python nos regaló el divino parche de carácter `@` ("arroba") que se posa elegante magnéticamente y físicamente justo arriba, apilado como techo en el mismo script de la función obligándola a someterse a ella.
3. **Casos Dorados de Uso Empresarial FANG:**
   - La Validación del Front (`@login_required_auth_token_secret`): Protege Rutas y bloquea ejecución abrupta si el usuario de Amazon incauto no tiene el JSON Web Token real inyectado.
   - Seguridad Antihackers (`@limitar_velocidad_DDoS`): Mide IPs y previene reventones limitantes en milisegundo al API EndPoint Ciber criminal de un bot.
   - Auditores Críticos (`@cronometrar_benchmark_db_tiempo`). Miden secretísimamente en nanosegundos el delay letal originado de tus APIs frente a las Bases.
