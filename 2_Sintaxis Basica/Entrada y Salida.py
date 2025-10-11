# La funcion mas utilizada y basica de Python es 'print()'.
# La función print() se usa para mostrar información por pantalla.
# Puede imprimir texto, números, variables o el resultado de expresiones.
print("Hola, mundo")
print(123)
print("La suma es:", 2 + 3)


print()


# Por defecto, print() agrega un salto de línea al final.
print("Línea 1")
print("Línea 2")  # Se imprime en una línea nueva


print()


# El parámetro 'end' permite definir qué se imprime al final en lugar del salto de línea por defecto.
# Por ejemplo, para imprimir todo en la misma línea:
print("Hola", end=" ")
print("mundo")  
# Hola mundo
print("A", end="-")
print("B", end="-")
print("C")  
# A-B-C


print()


# El parámetro 'sep' define el separador entre los argumentos de print().
# Por defecto, el separador es un espacio.
print("Python", "Java", "C++")              # Python Java C++
print("Python", "Java", "C++", sep=", ")    # Python, Java, C++
print("1", "2", "3", sep="-")               # 1-2-3


print()


# Imprimir variables y texto (formatos)
# 1) Concatenación (solo con strings)
nombre = "Stefano"
print("Hola " + nombre)  # Hola Stefano

# 2) Separación con comas (más flexible, convierte tipos automáticamente)
edad = 20
print("Tengo", edad, "años")  # Tengo 20 años

# 3) f-strings (forma moderna y recomendada)
print(f"Hola, mi nombre es {nombre} y tengo {edad} años")
# También se pueden hacer operaciones o llamadas dentro de llaves:
print(f"El año que viene tendré {edad + 1} años")


print()


# Caracteres especiales en strings
# Algunos caracteres tienen un significado especial:
# \n → salto de línea
# \t → tabulación
# \" → comillas dobles
# \' → comillas simples
# \\ → barra invertida literal

print("Hola\nMundo")
# Hola
# Mundo
print("Hola\tMundo")  # Hola    Mundo
print("Ella dijo: \"Hola\"")  # Ella dijo: "Hola"


print()


# La otra funcion mas usada y basica de Python es 'input()'.
# La función input() permite ingresar datos desde el teclado.
# Siempre devuelve un valor de tipo string (str).
nombre = input("Ingrese su nombre: ")
print("Hola", nombre)


print()


# Si querés que el dato ingresado sea un número, debés convertirlo explícitamente.
# De lo contrario, Python lo tratará como texto.
edad = input("Ingrese su edad: ")             # Esto es un dato de tipo str
edad = int(input("Ingrese su edad: "))        # Esto es un dato de tipo entero
altura = float(input("Ingrese su altura: "))  # Y esto uno de tipo float
print(f"Edad: {edad}, Altura: {altura}") 


print()


# Limitaciones de input():
# 1. Siempre devuelve texto (string).
# 2. No se puede forzar un tipo de dato directamente.
# 3. Puede generar errores si se ingresa algo no numérico al convertirlo.
# edad = int(input("Edad: "))  # Si se escribe "abc" → ValueError