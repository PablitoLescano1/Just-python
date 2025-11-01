# Operadores lógicos
# Se utilizan para combinar condiciones y siempre devuelven un valor booleano (True o False).

a = True
b = False


# AND (and): devuelve True solo si ambas condiciones son True.
# True and True   → True
# True and False  → False
# False and True  → False
# False and False → False
print(a and b)      # False
print(a and True)   # True


print()


# OR (or): devuelve True si al menos una condición es True.
# True or True   → True
# True or False  → True
# False or True  → True
# False or False → False
print(a or b)         # True
print(False or False) # False


print()


# NOT (not): invierte el valor de la condición.
# not True  → False
# not False → True
print(not a)  # False
print(not b)  # True