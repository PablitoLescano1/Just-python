# tipos de datos simples:

# Los tipos de datos simples son inmutables → una vez creados, su valor no puede modificarse.
# Son los tipos básicos que maneja Python para representar información elemental.


# enteros (int): números sin parte decimal.
    # Se pueden usar para operaciones aritméticas, índices, contadores, etc.
    # Admiten valores positivos, negativos y cero.

numero_entero = 10
numero_negativo = -5
cero = 0


print()


# flotantes (float): números con parte decimal.
    # Se utilizan para representar valores con decimales.
    # También pueden escribirse en notación científica (ej: 1.5e3 = 1500.0).

numero_decimal = 3.14
numero_cientifico = 1.5e3  # equivale a 1500.0


print()


# complejos (complex): números con parte real e imaginaria.
    # Se definen con la letra 'j' (parte imaginaria).
    # Son útiles en matemáticas, ingeniería o física.

numero_complejo = 2 + 3j
# Parte real: numero_complejo.real → 2.0
# Parte imaginaria: numero_complejo.imag → 3.0


print()


# cadenas de texto (str): secuencias de caracteres encerradas entre comillas simples('') o dobles("").
    # Son inmutables.
    # Se pueden concatenar con + y repetir con *.
    # Cada carácter tiene un índice (empezando desde 0).

cadena = "Hola mundo"


print()


# booleanos (bool): representan valores de verdad (True o False).
    # Derivan de los enteros → True equivale a 1, False equivale a 0.

valor_verdadero = True
valor_falso = False