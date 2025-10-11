# Operadores de pertenencia en Python
# Se usan para verificar si un valor está presente o no dentro de una colección

# Ejemplos con listas
numeros = [1, 2, 3, 4, 5]
print(3 in numeros)        # True → 3 está en la lista
print(6 in numeros)        # False → 6 no está en la lista
print(6 not in numeros)    # True → 6 no está en la lista

# Ejemplos con strings
palabra = "Python"
print("P" in palabra)      # True → "P" está en la palabra
print("x" in palabra)      # False → "x" no está en la palabra
print("x" not in palabra)  # True → "x" no está en la palabra

# Ejemplo con diccionarios (verifica las claves, no los valores)
edades = {"Ana": 25, "Luis": 30}
print("Ana" in edades)         # True → clave "Ana" existe
print(25 in edades)            # False → no busca valores
print("Pedro" not in edades)   # True → clave "Pedro" no existe


print()


# 'in' devuelve True si el valor está en la colección, False si no.
# 'not in' devuelve True si el valor no está en la colección