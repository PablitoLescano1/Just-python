# Las estructuras condicionales permiten ejecutar diferentes bloques de código
# dependiendo de si una condición es verdadera o falsa.
# Las condiciones se evalúan como valores booleanos (True o False).

edad = 18


# Condicional simple:
# Se ejecuta solo si la condición es verdadera.
# Sintaxis:
'''
if condicion_logica:
    bloque_a_ejecutar
'''

if edad >= 18:
    print("Sos mayor de edad")

if edad < 18:
    print("Sos menor de edad")  # No se ejecuta


print()


# Condicional compuesto:
# Consta de un 'if' y un 'else'.
# 'else' no acepta condición; se usa como bloque alternativo que se ejecuta
# cuando la condición del if es falsa.
# Sintaxis:
'''
if condicion_logica:
    bloque_a_ejecutar
else:
    bloque_a_ejecutar
'''

if edad >= 18:
    print("Sos mayor de edad")
else:
    print("Sos menor de edad")



# Condicional múltiple:
# Consta de 'if' y uno o varios 'elif' como caminos alternativos.
# Solo se ejecuta el primer bloque cuya condición sea verdadera.
# Sintaxis:
'''
if condicion_logica:
    bloque_a_ejecutar
elif condicion_logica:
    bloque_a_ejecutar
elif condicion_logica:
    bloque_a_ejecutar
else:
    bloque_a_ejecutar
'''

nota = 85

if nota >= 90:
    print("Excelente")
elif nota >= 70:
    print("Aprobado")
else:
    print("Desaprobado")



# Condicional anidado:
# Un condicional dentro de otro, útil para evaluar condiciones jerárquicas.
# Sintaxis:
'''
if condicion_logica:
    if condicion_logica:
        bloque_a_ejecutar
elif condicion_logica:
    if condicion_logica:
        bloque_a_ejecutar
    elif condicion_logica:
        bloque_a_ejecutar
    else:
        bloque_a_ejecutar
else:
    bloque_a_ejecutar
'''

edad = 20
tiene_dni = True

if edad >= 18:
    if tiene_dni:
        print("Podés ingresar")
    else:
        print("Necesitás DNI")
else:
    print("Sos menor de edad")


print()


# Nota:
# Python evalúa las condiciones de arriba hacia abajo.
# Una vez que encuentra una condición verdadera, ignora las demás.
# Si ninguna es verdadera, se ejecuta el bloque del 'else' (si existe).