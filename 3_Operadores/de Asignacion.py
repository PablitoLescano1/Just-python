# Operadores de asignación
# Se usan para asignar o actualizar el valor de una variable

# Asignación simple
x = 10       # Asigna 10 a la variable x


print()


# Asignaciones combinadas (actualizan el valor)
x += 5       # Equivalente a x = x + 5
print(x)     # 15

x -= 2       # Equivalente a x = x - 2
print(x)     # 13

x *= 3       # Equivalente a x = x * 3
print(x)     # 39

x /= 4       # Equivalente a x = x / 4
print(x)     # 9.75

x //= 2      # Equivalente a x = x // 2 (división entera)
print(x)     # 4.0

x %= 3       # Equivalente a x = x % 3 (módulo)
print(x)     # 1.0

x **= 2      # Equivalente a x = x ** 2 (potencia)
print(x)     # 1.0


print()


# Todos los operadores combinados modifican directamente el valor de la variable existente
# No es necesario reasignar manualmente, ya que la operación se realiza sobre la misma variable