# Estos métodos son muy útiles para limpiar o transformar strings de formas más específicas que los métodos comunes.

frase1 = "   ---Python es poderoso y genial---   "
frase2 = "Aprendiendo Python desde 0 con Stefano."


# .strip(caracteres): elimina espacios en blanco (u otros caracteres) al inicio y al final de la cadena.
# No modifica la cadena original, devuelve una nueva.
print(frase1.strip())           # '---Python es poderoso y genial---' (elimina solo los espacios)
print(frase1.strip(" -"))       # 'Python es poderoso y genial' (elimina espacios y guiones del inicio y final)

print(frase2.strip())           # 'Aprendiendo Python desde 0 con Stefano.' (no cambia)
print(frase2.strip("A."))       # 'prendiendo Python desde 0 con Stefano' (quita la 'A' inicial y el '.' final)


# .lstrip(caracteres): elimina espacios en blanco (u otros caracteres) solo al inicio de la cadena.
# No modifica la cadena original, devuelve una nueva.
print(frase1.lstrip())          # '---Python es poderoso y genial---   ' (elimina espacios del inicio)
print(frase1.lstrip(" -"))      # 'Python es poderoso y genial---   ' (elimina espacios y guiones del inicio)

print(frase2.lstrip())          # 'Aprendiendo Python desde 0 con Stefano.' (no cambia)
print(frase2.lstrip("A"))       # 'prendiendo Python desde 0 con Stefano.' (quita la 'A' inicial)


# .rstrip(caracteres): elimina espacios en blanco (u otros caracteres) solo al final de la cadena.
# No modifica la cadena original, devuelve una nueva.
print(frase1.rstrip())          # '   ---Python es poderoso y genial---' (elimina espacios del final)
print(frase1.rstrip(" -"))      # '   ---Python es poderoso y genial' (elimina espacios y guiones del final)

print(frase2.rstrip())          # 'Aprendiendo Python desde 0 con Stefano.' (no cambia)
print(frase2.rstrip(".o"))      # 'Aprendiendo Python desde 0 con Stefan' (quita '.' y 'o' del final)


# .encode(encoding='utf-8', errors='strict'): codifica la cadena en bytes usando la codificación indicada.
# No modifica la cadena original, devuelve un objeto bytes.
print(frase1.encode())                 # b'   ---Python es poderoso y genial---   '
print(frase1.encode("utf-8"))         # b'   ---Python es poderoso y genial---   '

print(frase2.encode("ascii", "ignore"))  # b'Aprendiendo Python desde 0 con Stefano.' (ignora caracteres no ASCII)


# .format(*args, **kwargs): permite insertar valores en una cadena usando llaves {}.
# No modifica la cadena original, devuelve una nueva.
print("Mensaje: {}".format(frase1))                     # 'Mensaje:    ---Python es poderoso y genial---   '
print("Saludo: {} y {}".format(frase1.strip(), frase2)) # 'Saludo: ---Python es poderoso y genial--- y Aprendiendo Python desde 0 con Stefano.'

print("Primera: {0}, Segunda: {1}".format(frase1.strip(), frase2))
# 'Primera: ---Python es poderoso y genial---, Segunda: Aprendiendo Python desde 0 con Stefano.'

print("Frase con nombre: {frase}".format(frase=frase2))
# 'Frase con nombre: Aprendiendo Python desde 0 con Stefano.'


# .format_map(mapping): similar a format(), pero recibe un diccionario para reemplazar llaves con nombres.
# No modifica la cadena original, devuelve una nueva.
datos = {"f1": frase1.strip(), "f2": frase2}
print("Primera frase: {f1}, Segunda frase: {f2}".format_map(datos))
# 'Primera frase: ---Python es poderoso y genial---, Segunda frase: Aprendiendo Python desde 0 con Stefano.'

personas = {"nombre": "Stefano", "curso": "Python"}
print("Hola {nombre}, bienvenido al curso de {curso}".format_map(personas))
# 'Hola Stefano, bienvenido al curso de Python'


# str.maketrans(x, y) o str.maketrans(dict): crea una tabla de traducción para usar con translate().
# Cada carácter de x se reemplaza por el correspondiente en y.
tabla = str.maketrans("aeiou", "12345")
print(frase2.translate(tabla))
# 'Apr3nd13nd4 Pyth4n d2sd2 0 c4n St2f4n4'

tabla2 = str.maketrans({"P": "-", "o": "*"})
print(frase1.translate(tabla2))
# '   ---*yth*n es p*der*s* y genial---   '


# .translate(tabla): reemplaza caracteres según una tabla de traducción creada con str.maketrans().
# Devuelve una nueva cadena, no modifica la original.
print(frase1.translate(tabla2))
# '   ---*yth*n es p*der*s* y genial---   '
print(frase2.translate(tabla))
# 'Apr3nd13nd4 Pyth4n d2sd2 0 c4n St2f4n4'


# .removeprefix(prefijo): elimina el prefijo indicado si la cadena lo tiene.
# Solo afecta el inicio de la cadena. Devuelve una nueva cadena.
print(frase1.removeprefix("   ---"))        # 'Python es poderoso y genial---   '
print(frase1.removeprefix("---"))           # '   Python es poderoso y genial---   '

print(frase2.removeprefix("Aprendiendo "))  # 'Python desde 0 con Stefano.' 
print(frase2.removeprefix("Python "))       # 'Aprendiendo Python desde 0 con Stefano.' 


# .removesuffix(sufijo): elimina el sufijo indicado si la cadena lo tiene.
# Solo afecta el final de la cadena. Devuelve una nueva cadena.
print(frase1.removesuffix("---   "))        # '   ---Python es poderoso y genial'
print(frase1.removesuffix("   ---"))        # '   ---Python es poderoso y genial---'

print(frase2.removesuffix("."))             # 'Aprendiendo Python desde 0 con Stefano'
print(frase2.removesuffix("Stefano."))      # 'Aprendiendo Python desde 0 con '
