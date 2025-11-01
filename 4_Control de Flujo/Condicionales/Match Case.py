# Permite comparar el valor de una variable contra múltiples patrones y actuar según el caso que coincida.
# Es una forma moderna y más potente que la estructura if/elif/else.
# A diferencia de 'if/elif/else', no solo compara valores, sino también *estructuras de datos y tipos*.


# Su sintaxis básica es:
# match expresión:
#     case patrón1:
#         bloque de código
#     case patrón2:
#         bloque de código
#     case _:
#         bloque por defecto (similar a else en if/else)


# Ejemplo básico:
color = "rojo"
match color:
    case "rojo":
        print("Alto")
    case "amarillo":
        print("Precaución")
    case "verde":
        print("Avance")
    case _:
        print("Color no reconocido")

# En este ejemplo:
# 'match' compara el valor de 'color' con los distintos casos.
# Cuando encuentra uno que coincide, ejecuta ese bloque y termina la estructura.
# El símbolo '_' representa un comodín (wildcard) que coincide con cualquier valor.
# Si no hay un caso por defecto 'case _:' y no se da ninguna condición, no se ejecutará nada.


print()


# Match también puede trabajar con estructuras de datos (tuplas, listas, diccionarios, clases, etc.).

# Ejemplo:
letra = "a"
match letra:
    case ("a" | "e" | "i" | "o" | "u"):
        print("Es una vocal")
    case _:
        print("Es una consonante")

# En este ejemplo:
# El operador "|" (pipe) permite combinar varios patrones en uno solo.


print()


# Y puede desempaquetar valores directamente dentro del patrón.

# Ejemplo con tuplas:
punto = (3, 0)
match punto:
    case (0, 0):
        print("El punto está en el origen")
    case (x, 0):
        print(f"El punto está sobre el eje X en x={x}")
    case (0, y):
        print(f"El punto está sobre el eje Y en y={y}")
    case (x, y):
        print(f"El punto está en las coordenadas x={x}, y={y}")

# En este ejemplo:
# - Si la tupla coincide con (0,0), se ejecuta el primer caso.
# - Si el segundo valor es 0, se cumple el patrón (x,0) y se guarda el primer valor en la variable x.
# - Si el primer valor es 0, se guarda el segundo valor en y.
# - Si no coincide con los anteriores, se ejecuta el último patrón (x,y).


print()


# También se pueden usar condiciones dentro de los patrones usando "if" (guardias).

numero = 10
match numero:
    case n if n > 0:
        print("El número es positivo")
    case n if n < 0:
        print("El número es negativo")
    case 0:
        print("El número es cero")

# En este ejemplo:
# Los patrones tienen condiciones adicionales ('guardias').
# Si el patrón coincide, pero la condición 'if' no se cumple, Python continúa al siguiente caso.


print()


# Ejemplo con listas y estructuras anidadas.
datos = ["Juan", 25, "Argentina"]
match datos:
    case [nombre, edad, pais]:
        print(f"Nombre: {nombre}, Edad: {edad}, País: {pais}")
    case _:
        print("Estructura desconocida")

# En este ejemplo:
# El patrón [nombre, edad, pais] coincide con cualquier lista de 3 elementos
# y automáticamente desempaqueta sus valores en las variables correspondientes.


print()


# Ejemplo con diccionarios (usando pattern matching por claves).
persona = {"nombre": "Ana", "edad": 30}
match persona:
    case {"nombre": nombre, "edad": edad}:
        print(f"Nombre: {nombre}, Edad: {edad}")
    case {"nombre": nombre}:
        print(f"Solo se proporcionó el nombre: {nombre}")
    case _:
        print("No coincide con ningún patrón")

# En este ejemplo:
# Python permite hacer coincidencia parcial por claves.
# Si las claves del patrón no existen en el diccionario, no se considera coincidencia.


print()


# Ejemplo con clases personalizadas (usando atributos).
class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

p = Persona("Carlos", 22)

match p:
    case Persona(nombre="Carlos", edad=22):
        print("Coincidencia exacta con la persona Carlos de 22 años.")
    case Persona(nombre=nombre, edad=edad):
        print(f"Persona detectada: {nombre}, {edad} años.")
    case _:
        print("No se reconoce el objeto.")

# En este ejemplo:
# Python usa internamente __match_args__ para comparar atributos de una clase.
# Por defecto, coincide usando los nombres de los parámetros del constructor (__init__).


print()


# RESUMEN GENERAL:
# - match reemplaza a if/elif/else cuando se desea comparar un valor con muchos casos.
# - Permite patrones complejos: tuplas, listas, diccionarios, clases, etc.
# - El símbolo "_" actúa como comodín (caso por defecto).
# - Puede usar "if" dentro de los patrones (guardias).


# Ejemplo final combinado:
def describir_dato(dato):
    match dato:
        case int():
            print("Es un número entero.")
        case float():
            print("Es un número decimal.")
        case str() if dato.isnumeric():
            print("Es una cadena numérica.")
        case str():
            print("Es una cadena de texto.")
        case list():
            print("Es una lista.")
        case dict():
            print("Es un diccionario.")
        case _:
            print("Tipo no identificado.")


describir_dato(42)
describir_dato(3.14)
describir_dato("123")
describir_dato("Hola")
describir_dato([1, 2, 3])
describir_dato({"a": 1})