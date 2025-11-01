# La estructura de control 'while' permite repetir un bloque de código mientras se cumpla una condición.
# Es un tipo de bucle que se usa cuando no se conoce de antemano cuántas veces debe repetirse el bloque.
# Su sintaxis es:

# while condición:
#     bloque de código

# El bucle se ejecuta mientras la condición sea True (verdadera).
# Cuando la condición pasa a False, el bucle se detiene.
# Es importante que dentro del bucle haya algo que modifique la condición,
# de lo contrario el bucle no terminará nunca (bucle infinito).


contador = 1
while contador <= 5:
    print("Iteración número:", contador)
    contador += 1  # Se incrementa el contador en 1 cada vez
# Se imprime del 1 al 5


print()


# Si la condición nunca se vuelve False, el bucle será infinito (no se detendrá solo).
# Ejemplo de bucle infinito (no ejecutar así):
# while True:
#     print("Esto se repetirá para siempre")

# Para detener un bucle infinito manualmente, se usa Ctrl + C en la consola.


print()


# El bucle 'while' se usa comúnmente cuando queremos que algo se repita hasta que ocurra cierta condición.
# Por ejemplo: pedir una contraseña hasta que sea correcta.
contraseña = "python123"
ingreso = input("Ingrese la contraseña: ")

while ingreso != contraseña:
    print("Contraseña incorrecta. Intente de nuevo.")
    ingreso = input("Ingrese la contraseña: ")

print("Acceso concedido. Bienvenido, usuario.")


print()


# También se puede usar 'while' como contador o acumulador.
# Ejemplo: sumar los números del 1 al 5
i = 1
suma = 0
while i <= 5:
    suma += i
    print("Sumando:", i, "→ Total parcial:", suma)
    i += 1

print("La suma total es:", suma)

if suma == 15:
    print("La suma es correcta.")


print()


# Bucle while anidado (while dentro de otro while)
# Ejemplo: mostrar una tabla simple de multiplicar
filas = 1
while filas <= 3:
    columnas = 1
    while columnas <= 3:
        print(f"{filas} x {columnas} = {filas * columnas}")
        columnas += 1
    filas += 1
    print("--- Fin de una fila ---")

# Este ejemplo muestra cómo se puede usar un while dentro de otro
# para recorrer estructuras de dos dimensiones (como filas y columnas).