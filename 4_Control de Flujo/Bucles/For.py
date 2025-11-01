# El bucle 'for' se utiliza para recorrer elementos de una secuencia (lista, tupla, cadena, etc.)
# A diferencia del bucle 'while', el 'for' sabe de antemano cuántas veces se repetirá el bloque de código.
# Su estructura es:

# for variable in secuencia:
#     bloque de código

# En cada iteración, la variable toma el valor de un elemento de la secuencia.


print()


# Ejemplo 1: recorrer una lista
nombres = ['Ana', 'Juan', 'Pedro']

for nombre in nombres:
    print('Hola', nombre)
# Recorre cada elemento de la lista e imprime un saludo por cada uno.


print()


# Ejemplo 2: recorrer una cadena
palabra = 'Python'

for letra in palabra:
    print(letra)
# Imprime cada carácter de la cadena uno por uno.


print()


# Ejemplo 3: recorrer una tupla
colores = ('rojo', 'verde', 'azul')

for color in colores:
    print('Color:', color)
# Funciona igual que con listas, recorriendo cada elemento de la tupla.


print()


# Ejemplo 4: recorrer una lista anidada (lista dentro de otra lista)
matriz = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

for fila in matriz:
    for valor in fila:
        print(valor, end=' ')
    print()
# Imprime la matriz en formato de tabla.
# El bucle externo recorre cada fila (sublista) y el interno recorre los elementos de la fila.


print()


# Ejemplo 5: recorrer una cadena y generar una nueva cadena en mayúsculas
texto = 'python'
resultado = ''

for letra in texto:
    resultado += letra.upper()

print('Texto en mayúsculas:', resultado)


print()


# Ejemplo 6: recorrer elementos y generar una nueva lista con operaciones
numeros = [2, 4, 6, 8]
cuadrados = []

for numero in numeros:
    cuadrados.append(numero ** 2)

print('Números:', numeros)
print('Cuadrados:', cuadrados)


print()


# Ejemplo 7: recorrer caracteres y filtrar solo las vocales
frase = 'Hola mundo'
vocales = 'aeiou'
resultado = ''

for letra in frase:
    if letra.lower() in vocales:
        resultado += letra

print('Vocales encontradas:', resultado)
# Se recorren todos los caracteres y se agregan solo las vocales a la nueva cadena.