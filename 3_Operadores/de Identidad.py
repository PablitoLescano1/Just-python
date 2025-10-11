# Los operadores de identidad en Python:
# Se usan para comparar si dos variables hacen referencia al mismo objeto en memoria, no solo si sus valores son iguales.

# Ejemplo con enteros
a = 5
b = 5
c = 10
print(a is b)      # True → a y b apuntan al mismo objeto en memoria
print(a is c)      # False → a y c son objetos distintos
print(a is not c)  # True → a y c no son el mismo objeto

# Ejemplo con listas
lista1 = [1, 2, 3]
lista2 = [1, 2, 3]
lista3 = lista1
print(lista1 is lista2)      # False → aunque tengan los mismos valores, son listas diferentes en memoria
print(lista1 is lista3)      # True → lista3 referencia al mismo objeto que lista1
print(lista1 is not lista2)  # True → no son el mismo objeto


print()


# 'is' devuelve True si ambos apuntan al mismo objeto en memoria.
# 'is not' devuelve True si son objetos distintos.
# Es distinto de '==', que compara valores, no identidades.