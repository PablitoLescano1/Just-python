# Los métodos de verificación de contenido sirven para comprobar si la cadena cumple ciertas condiciones.
# todos devuelven un booleano.

frase1 = "HolaMundo"
frase2 = "123"
frase3 = "Aprender-Python-ES-Fácil"


# .isalnum(): verifica que todos los caracteres de la cadena sean alfanuméricos (a-z, A-Z, 0-9)
# Devuelve False si hay espacios, signos o símbolos
print(frase1.isalnum())  # True
print(frase2.isalnum())  # True
print(frase3.isalnum())  # False (tiene guiones '-')


# .isalpha(): verifica que todos los caracteres de la cadena sean letras
print(frase1.isalpha())  # True
print(frase2.isalpha())  # False (tiene comas ',')
print(frase3.isalpha())  # False (tiene guiones '-' y acentos, el acento también hace que no cuente como alfabético puro)


# .isdigit(): verifica que todos los caracteres de la cadena sean dígitos
print(frase1.isdigit())  # False (no tiene números)
print(frase2.isdigit())  # True
print(frase3.isdigit())  # False


# .isdecimal(): verifica que todos los caracteres de la cadena sean dígitos decimales (0-9), sin símbolos ni letras
# No acepta símbolos, letras ni números con punto decimal
print(frase1.isdecimal())  # False (no tiene números)
print(frase2.isdecimal())  # True
print(frase3.isdecimal())  # False (no tiene números)


# .isnumeric(): verifica que todos los caracteres de la cadena sean números (0-9, romanos, subíndices, superíndices)
print(frase1.isnumeric())  # False (no tiene números)
print(frase2.isnumeric())  # True
print(frase3.isnumeric())  # False (no tiene números)


# .islower(): verifica que todos los caracteres de la cadena sean minúsculas
# Ignora caracteres que no son letras (números, símbolos)
print(frase1.islower())  # False (contiene mayúsculas)
print(frase2.islower())  # False (no tiene minúsculas)
print(frase3.islower())  # False (contiene mayúsculas y guiones '-')


# .isupper(): verifica que todos los caracteres de la cadena sean mayúsculas
# Ignora caracteres que no son letras (números, símbolos)
print(frase1.isupper())  # False (contiene minúsculas)
print(frase2.isupper())  # False (no tiene mayúsculas)
print(frase3.isupper())  # False (contiene minúsculas)


# .isspace(): verifica que todos los caracteres de la cadena sean espacios en blanco (' ', \t, \n, \r, \v, \f)
print(frase1.isspace())  # False (contiene otros caracteres)
print(frase2.isspace())  # False (contiene otros caracteres)
print(frase3.isspace())  # False (contiene otros caracteres)


# .istitle(): verifica que cada palabra comience con mayúscula y el resto en minúscula
# Los números o símbolos no afectan la verificación
print(frase1.istitle())  # True
print(frase2.istitle())  # False (solo tiene números)
print(frase3.istitle())  # True


# .startswith(subcadena, inicio, fin): verifica que la cadena comience con la subcadena indicada
# El inicio y fin son opcionales para buscar dentro de un rango
print(frase1.startswith('Hola'))      # True
print(frase2.startswith(' '))         # False (la cadena no comienza con un espacio ' ')
print(frase3.startswith('Python', 9)) # True (la cadena comienza con 'Python' a partir del índice 9)


# .endswith(subcadena, inicio, fin): verifica que la cadena termine con la subcadena indicada
# El inicio y fin son opcionales para buscar dentro de un rango
print(frase1.endswith('Mundo'))   # True
print(frase2.endswith('3'))       # True
print(frase3.endswith('Fácil'))   # True