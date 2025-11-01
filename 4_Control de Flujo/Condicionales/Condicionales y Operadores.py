# En los condicionales se pueden usar casi todos los operadores


# 1. Operadores de comparación (relacionales)
x = 10
y = 5

if x > y:
    print("x es mayor que y")

if x == 10:
    print("x es igual a 10")

if y != 10:
    print("y es distinto de 10")

if y <= x:
    print("y es menor o igual que x")


print()


# 2. Operadores lógicos
edad = 20

if edad >= 18 and edad < 30:
    print("La persona es un joven adulto")

if edad < 18 or edad > 65:
    print("Fuera del rango laboral")
else:
    print("Dentro del rango laboral")

activo = True
if not activo:
    print("Usuario inactivo")
else:
    print("Usuario activo")


print()


# 3. Operadores de pertenencia
letra = "a"
if letra in "Python":
    print("La letra está en la palabra")

frutas = ["manzana", "pera", "uva"]
if "banana" in frutas:
    print("La lista contiene banana")  # no se ejecuta

if "banana" not in frutas:
    print("No hay banana en la lista")


print()


# 4. Operadores de identidad
a = [1, 2, 3]
b = a       # b apunta al mismo objeto que a
c = [1, 2, 3]  # c es una lista distinta con los mismos valores

if a is b:
    print("a y b son el mismo objeto")

if a is not c:
    print("a y c no son el mismo objeto")


print()


# 5. Operadores aritméticos dentro de condicionales
num1 = 5
num2 = 3

if (num1 + num2) > 6:
    print("La suma es mayor que 6")

if (num1 * num2) == 15:
    print("El producto es 15")

if (num1 - num2) != 0:
    print("La resta no es cero")


print()


# 6. Operadores de asignación
# No se usan directamente en condicionales; usar '==' para comparar valores
x = 10
if x == 10:
    print("x vale 10")