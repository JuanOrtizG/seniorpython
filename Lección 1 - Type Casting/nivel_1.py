# Nivel 1 (Junior): Cast explícito fundamental (str, int, float)
# Objetivo: Forzar la transmutación simple de tipos al usar input o concatenciones.

# --- Escenario: Payload Recibido de una web API ---
# Todo lo que viaja por internet en JSON o textos en base llega como str
campo_edad_web = "42"  
peso_calculado = 76.5

# Transmuta: String -> Integer (Texto crudo a número de operaciones)
variable_operacional_int = int(campo_edad_web)
edad_sumada = variable_operacional_int + 2

print(f"Edad alterada matemáticamente exitosa: {edad_sumada}")

# Transmuta: Float -> String (Número a texto de visualización humana)
# Nota mental: Las F-strings automatizan esto por debajo, pero hacerlo así
# es la forma explícitita en versiones heredadas.
reporte_textual = "El peso del registro indica " + str(peso_calculado) + " Kgs."

# Transmuta a Reversa de Precisión Int -> Float
valor_precision = float(100)
print(f"Valor a precisión bancaria (int a float): {valor_precision}")
