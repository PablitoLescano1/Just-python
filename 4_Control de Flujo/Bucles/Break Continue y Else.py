# El bloque 'break' en un bucle while
# La palabra clave 'break' se usa para SALIR de un bucle antes de que la condición sea falsa.
# Sirve para interrumpir el ciclo manualmente cuando se cumple algo específico.

contador = 1
while contador <= 5:
    print("Contador actual:", contador)
    if contador == 3:
        print("Se alcanza el 3, saliendo del bucle...")
        break  # El bucle termina inmediatamente
    contador += 1


print()


# El bloque 'continue' en un bucle while
# Permite saltar al siguiente ciclo sin ejecutar el resto del bloque actual
# Ejemplo: imprimir solo números impares entre 1 y 5
numero = 0
while numero < 5:
    numero += 1
    if numero % 2 == 0:
        continue  # Si el número es par, salta el resto del código y vuelve al while
    print("Número impar:", numero)


print()


# El bloque 'else' en un bucle while
# Se ejecuta cuando la condición del while deja de cumplirse SIN usar 'break'
contador = 1
while contador <= 3:
    print("Contando:", contador)
    contador += 1
else:
    print("El bucle terminó normalmente (sin break)")


print()


# Combinación: break y else en un bucle while
# Si se usa 'break', el bloque 'else' no se ejecuta
secreto = 4
intento = 0
while intento != secreto:
    intento = int(input("Adivine el número (1 al 5): "))
    if intento == secreto:
        print("¡Número correcto!")
        break  # Sale del bucle
    else:
        print("Incorrecto, inténtelo de nuevo.")
else:
    print("Fin del juego (no se acertó el número)")


print()


# El bloque 'break' en un bucle for
# Interrumpe el bucle cuando se cumple la condición
frutas = ["manzana", "pera", "plátano", "naranja"]
for fruta in frutas:
    print("Revisando fruta:", fruta)
    if fruta == "plátano":
        print("Se encontró el plátano, saliendo del bucle...")
        break


print()


# El bloque 'continue' en un bucle for
# Salta la iteración actual y continúa con la siguiente
for numero in range(1, 6):
    if numero % 2 == 0:
        continue  # Si es par, no imprime
    print("Número impar:", numero)


print()


# El bloque 'else' en un bucle for
# Se ejecuta solo si el bucle termina sin usar 'break'
letras = "Python"
for letra in letras:
    print(letra)
else:
    print("Bucle for finalizado sin interrupciones")


print()


# Combinación: break y else en un bucle for
# Si se usa 'break', el bloque 'else' no se ejecuta
numeros = [2, 4, 6, 8, 10]
secreto = 6
for n in numeros:
    if n == secreto:
        print("Número secreto encontrado:", n)
        break
else:
    print("Número secreto no encontrado en la lista")