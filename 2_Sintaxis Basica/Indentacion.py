# La indentación en Python es el espacio que se deja al inicio de una línea de código.
# Sirve para definir qué instrucciones pertenecen a qué bloque (por ejemplo, dentro de un if, un bucle o una función).
# En Python, la indentación NO es opcional: si no se respeta correctamente, el programa no se ejecuta.
# Se recomienda usar 4 espacios por nivel de indentación (PEP 8).

# Ejemplos correctos

if True:
    print("Esto está dentro del bloque")
    print("Esto también está dentro")

print("Esto está fuera del bloque")


if True:
    print("Nivel 1")
    if True:
        print("Nivel 2")
        if True:
            print("Nivel 3")
    print("De nuevo nivel 1")


for i in range(3):
    print("Iteración:", i)
print("Fin del bucle")  # Esto está fuera del bucle


def saludar(nombre):
    if nombre:
        print(f"Hola, {nombre}")
    else:
        print("No ingresaste un nombre")


saludar("Stefano")
saludar("")


print()


# Ejemplos de errores comunes (comentados para no romper el código)

# Falta de indentación en un bloque:
# if True:
# print("Hola")  # → IndentationError: se esperaba un bloque indentado

# Mezcla de espacios y tabulaciones:
if True:
    print("Hola")   # con 4 espacios
# 	print("Mundo")   # con tab → TabError: uso inconsistente de tabs y espacios

# Nivel de indentación incorrecto (rompe consistencia PEP 8):
if True:
        print("Hola")   # 8 espacios en vez de 4, aunque Python lo acepta

# Código fuera de bloque dentro de una función:
# def saludar(nombre):
# print(f"Hola, {nombre}")  → IndentationError: debe estar indentado dentro de la función

# Mezcla de niveles dentro del mismo bloque:
# if True:
#     print("Hola")       # 4 espacios
#       print("Mundo")    # 6 espacios → Error de consistencia aunque Python lo lea