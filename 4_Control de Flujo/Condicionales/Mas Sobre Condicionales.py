# Condicional en una sola línea (expresión condicional / operador ternario)
# Forma abreviada de if/else, útil para asignar un valor o ejecutar una acción según una condición.

edad = 17
mensaje = "Mayor de edad" if edad >= 18 else "Menor de edad"
print(mensaje)


numero = 10
resultado = "Par" if numero % 2 == 0 else "Impar"
print(resultado)


nota = 8
estado = "Aprobado" if 6 <= nota <= 10 else "Reprobado"
print(estado)


def verificar_numero(n):
    return "Positivo" if n > 0 else "Negativo o cero"


print(verificar_numero(5))
print(verificar_numero(-2))


x = 4
print("Mayor que 5" if x > 5 else "Menor o igual a 5")


# Incluso se pueden anidar condicionales ternarios
edad = 20
mensaje = "Adulto" if edad >= 18 else "Menor"
mensaje += " y mayor de 30" if edad > 30 else ""
print(mensaje)


print()


# Uso de if con valores que se evalúan como True o False
# Falsy: False, 0, 0.0, '', [], {}, None
# Truthy: cualquier otro valor distinto de los anteriores

texto = ""
if texto:
    print("El texto no está vacío")
else:
    print("El texto está vacío")


numero = 0
if numero:
    print("Número distinto de cero")
else:
    print("Número es cero")


print()


# Errores comunes en condicionales

# 1. Usar '=' en lugar de '==' en la condición
# if x = 5:  # Incorrecto: '=' asigna, no compara
# if x == 5: # Correcto

# 2. Olvidar los dos puntos al final del if/elif/else
# if x == 5  # Incorrecto, falta ':'

# 3. Indentar mal el bloque
# if x > 0:
# print("Positivo")  # Incorrecto, falta indentación
#     print("Positivo")  # Correcto

# 4. Confundir operadores de asignación con comparación
# if x += 1:  # Incorrecto, no se puede usar dentro de un if
# if x == 1:  # Correcto