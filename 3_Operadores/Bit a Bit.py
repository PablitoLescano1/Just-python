# Operadores bit a bit
# Realizan operaciones directamente sobre los bits de los números enteros.
# Trabajan con la representación binaria de los valores.
# Son útiles en programación de bajo nivel, optimización y manipulación de datos binarios.

# Recordatorio:
# Los números enteros en Python se almacenan en binario.
# Por ejemplo:
# 5 en binario: 0b0101
# 3 en binario: 0b0011


print()


# Operador AND (&)
# Compara bit a bit, devolviendo 1 solo si ambos bits son 1.
a = 5  # 0101
b = 3  # 0011
resultado = a & b
print(resultado)      # 1
print(bin(resultado)) # 0b1


print()


# Operador OR (|)
# Devuelve 1 si al menos uno de los bits es 1.
resultado = a | b
print(resultado)      # 7
print(bin(resultado)) # 0b111


print()


# Operador XOR (^)
# Devuelve 1 si los bits son diferentes.
resultado = a ^ b
print(resultado)      # 6
print(bin(resultado)) # 0b110


print()


# Operador NOT (~)
# Invierte todos los bits (cambia 1 por 0 y 0 por 1).
# En Python, los enteros son de precisión ilimitada, por lo que ~a = -(a+1)
resultado = ~a
print(resultado)      # -6
print(bin(resultado)) # -0b110


print()


# Desplazamiento a la izquierda (<<)
# Desplaza los bits hacia la izquierda, agregando ceros a la derecha.
# Equivale a multiplicar por 2^n.
resultado = a << 1
print(resultado)      # 10
print(bin(resultado)) # 0b1010


print()


# Desplazamiento a la derecha (>>)
# Desplaza los bits hacia la derecha, eliminando los bits menos significativos.
# Equivale a dividir por 2^n (sin decimales).
a = 10  # 1010
resultado = a >> 1
print(resultado)      # 5
print(bin(resultado)) # 0b101


print()


# Combinaciones prácticas
x = 12   # 1100
y = 7    # 0111
print(x & y)   # 4   → 0100
print(x | y)   # 15  → 1111
print(x ^ y)   # 11  → 1011
print(~x)      # -13 → complemento a dos
print(x << 2)  # 48  → 110000
print(x >> 2)  # 3   → 0011


print()


# Operaciones comunes con bits
# Verificar si un bit está activado
n = 13  # 1101
bit = 2
if n & (1 << bit):
    print(f"El bit {bit} está activado")


print()


# Activar (encender) un bit específico
n = 8   # 1000
bit = 1
n |= (1 << bit)
print(bin(n))  # 0b1010


print()


# Apagar (poner en 0) un bit específico
bit = 3
n &= ~(1 << bit)
print(bin(n))  # 0b10


print()


# Alternar (cambiar de 0 a 1 o viceversa) un bit específico
bit = 0
n ^= (1 << bit)
print(bin(n))  # 0b11


print()


# Bitwise con booleanos
# Los operadores bit a bit también funcionan con valores booleanos (True = 1, False = 0)
a = True
b = False
print(a & b)  # False
print(a | b)  # True
print(a ^ b)  # True
print(~a)     # -2  (porque ~1 = -(1+1))


print()


# Prioridad de operadores bit a bit
# Orden de precedencia (de mayor a menor):
# 1. ~       (NOT)
# 2. <<, >>  (desplazamientos)
# 3. &       (AND)
# 4. ^       (XOR)
# 5. |       (OR)
# Nota: todos los operadores bit a bit tienen menor prioridad que los aritméticos (+, -, *, /)
x = 5
y = 3
z = 1
resultado = x | y & z   # primero se evalúa y & z, luego x | resultado
print(resultado)


print()


# Comparación con operadores lógicos
# Bit a bit (&, |, ^, ~) → trabajan a nivel de bits
# Lógicos (and, or, not) → trabajan con valores booleanos completos
a = True
b = False
print(a and b)  # False  → operador lógico
print(a & b)    # False  → operador bit a bit (también funciona con bool)


print()


# Visualización binaria con f-strings
# Permite ver fácilmente el resultado de operaciones bit a bit
x = 5
y = 3
print(f"x: {x:08b}")       # 00000101
print(f"y: {y:08b}")       # 00000011
print(f"x & y: {x & y:08b}")
print(f"x | y: {x | y:08b}")
print(f"x ^ y: {x ^ y:08b}")