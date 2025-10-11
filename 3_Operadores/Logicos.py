# Operadores lógicos en Python
# Se usan para combinar condiciones y siempre devuelven un valor booleano (True o False)

# AND (and): devuelve True solo si ambas condiciones son True
a = True
b = False
print(a and b)      # False
print(a and True)   # True

# OR (or): devuelve True si al menos una condición es True
print(a or b)       # True
print(False or False)  # False

# NOT (not): invierte el valor de la condición
print(not a)        # False
print(not b)        # True