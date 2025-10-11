# Las variables son espacios en memoria donde se almacenan datos a los que podés acceder mediante un nombre.

# Las variables se definen escribiendo el nombre de la variable seguido de un "=" y el valor de la misma.
nombre = 'Stefano'   # La variable llamada 'nombre' tiene como valor 'Stefano'.
edad = 20            # La variable llamada 'edad' tiene como valor 20.
numeros = [1, 2, 3]  # La variable llamada 'numeros' tiene como valor una lista con números.

# Podés definir muchas variables en una sola línea.
a, b, c = 1, 2, 3  # Tené en cuenta el índice de cada nombre y valor.

# Podés definir muchas variables con un mismo valor sin tener que repetirlo.
a = b = c = 0


print()


# Podés cambiar el valor de una variable en cualquier momento.
x = 1
x = x + 1  # x = 2

# Incluso podés cambiar el tipo de variable.
x = 1      # int
x = 'Hola' # str
print(x)   # Hola


print()


# A la hora de nombrar las variables hay que tener en cuenta varias cosas:

# No pueden empezar con números:
# 3tres = 3     # Error
# 50s = 50      # Error

# No pueden contener espacios o símbolos:
# nombr* = 'Stefano'  # Error
# edad+ = 20          # Error

# Son sensibles a mayúsculas y minúsculas:
apellido = 'bertone'
Apellido = 'Bertone'
APELLIDO = 'BERTONE'
# Las tres variables son diferentes aunque se llamen igual.


print()


# Una buena práctica es usar nombres descriptivos.
# Se recomienda usar el formato snake_case para nombrar variables.
max_usuarios = 100
dias_anuales = 365


print()


# En Python no existen las constantes (variables que no cambian su valor nunca),
# pero se suele escribir en mayúsculas para referirse a ellas.
PI = 3.1416
HORAS_DIARIAS = 24


print()


# Uso del guion bajo (_) como variable temporal o de descarte
# Se utiliza cuando no necesitamos usar un valor o resultado.
# Es una convención, no una regla: Python permite usar '_' como cualquier variable,
# pero por claridad se reserva para indicar "valor que no se usa".

x, _ = (1, 2)  # Ignoramos el segundo valor
for _ in range(3):
    print("Hola")  # No nos interesa el índice del bucle

# También puede combinarse con * para ignorar varios valores
primero, *_, ultimo = [1, 2, 3, 4, 5]
print(primero, ultimo)  # 1 5


print()


# Las variables pueden ser mutables o inmutables, cada una con propiedades diferentes:
#   - Mutables: listas, diccionarios, sets → se pueden modificar sin cambiar la variable.
#   - Inmutables: números, strings, tuplas → cambiar el valor crea un nuevo objeto.