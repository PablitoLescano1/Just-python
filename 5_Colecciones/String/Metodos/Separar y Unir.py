# Los métodos de separar y unir sirven para transformar cadenas en listas y listas en cadenas.

frase1 = "Python es genial.\nPython es poderoso!\nAprende cada día."
frase2 = "Aprendiendo Python desde 0 con Stefano."


# .split(separador, maxsplit): divide la cadena en una lista.
# El separador por defecto es el espacio. maxsplit limita la cantidad de divisiones.
# Sensible a mayúsculas/minúsculas. No modifica la cadena original.
print(frase1.split())           # ['Python', 'es', 'genial.', 'Python', 'es', 'poderoso!', 'Aprende', 'cada', 'día.']
print(frase1.split(".", 1))     # ['Python es genial', '\nPython es poderoso!\nAprende cada día.']

print(frase2.split())           # ['Aprendiendo', 'Python', 'desde', '0', 'con', 'Stefano.']
print(frase2.split(" ", 3))     # ['Aprendiendo', 'Python', 'desde', '0 con Stefano.']


# .rsplit(separador, maxsplit): divide la cadena en una lista, comenzando desde el final.
# Si no se indica separador, usa el espacio por defecto.
# maxsplit limita el número de divisiones empezando desde el final.
# Sensible a mayúsculas/minúsculas. No modifica la cadena original.
print(frase1.rsplit())           # ['Python', 'es', 'genial.', 'Python', 'es', 'poderoso!', 'Aprende', 'cada', 'día.']
print(frase1.rsplit(" ", 2))     # ['Python es genial.\nPython es poderoso!\nAprende cada', 'día.']

print(frase2.rsplit())           # ['Aprendiendo', 'Python', 'desde', '0', 'con', 'Stefano.']
print(frase2.rsplit(" ", 3))     # ['Aprendiendo', 'Python', 'desde', '0 con Stefano.']


# .splitlines(keepends=False): divide la cadena en una lista, separando por saltos de línea (\n).
# Si keepends=True, conserva los caracteres de salto de línea en los elementos resultantes.
# No recibe separador personalizado, solo detecta saltos de línea.
# No modifica la cadena original.
print(frase1.splitlines())          # ['Python es genial.', 'Python es poderoso!', 'Aprende cada día.']
print(frase1.splitlines(True))      # ['Python es genial.\n', 'Python es poderoso!\n', 'Aprende cada día.']

print(frase2.splitlines())          # ['Aprendiendo Python desde 0 con Stefano.']
print(frase2.splitlines(True))      # ['Aprendiendo Python desde 0 con Stefano.']


# .partition(sep): divide la cadena en 3 partes: antes, separador y después.
# Si el separador no se encuentra, devuelve la cadena original y dos cadenas vacías.
print(frase1.partition("Python"))   # ('', 'Python', ' es genial.\nPython es poderoso!\nAprende cada día.')
print(frase2.partition("Python"))   # ('Aprendiendo ', 'Python', ' desde 0 con Stefano.')


# .rpartition(sep): igual que partition, pero busca desde la derecha.
print(frase1.rpartition("Python"))  # ('Python es genial.\nPython es poderoso!\nAprende cada día.', '', '')
print(frase2.rpartition("Python"))  # ('Aprendiendo ', 'Python', ' desde 0 con Stefano.')


# .join(iterable): une los elementos de un iterable (como una lista) en una sola cadena.
# La cadena desde la que se llama actúa como separador.
palabras1 = frase1.split()
palabras2 = frase2.split()

print(" ".join(palabras1))     # 'Python es genial. Python es poderoso! Aprende cada día.'
print("-".join(palabras2))     # 'Aprendiendo-Python-desde-0-con-Stefano.'