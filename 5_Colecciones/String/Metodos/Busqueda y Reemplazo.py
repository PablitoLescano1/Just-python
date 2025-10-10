# Los métodos de búsqueda y reemplazo sirven para localizar, contar o modificar partes específicas de un texto.

frase1 = "Python es genial, Python es poderoso!"
frase2 = "Aprendiendo Python desde 0 con Stefano."


# .find(subcadena, inicio, fin): devuelve el índice de la primera aparición (o -1 si no existe)
# puede recibir índices opcionales de inicio y fin
# sensible a mayúsculas/minúsculas
print(frase1.find("Python"))          # 0 (primera aparición desde el inicio)
print(frase1.find("Python", 10))      # 17 (busca a partir del índice 10, salta el primero)

print(frase2.find("Python"))          # 13 (encontrada en la posición 13)
print(frase2.find("Python", 0, 10))   # -1 (no aparece dentro del rango indicado)


# .rfind(subcadena, inicio, fin): busca la subcadena desde el final hacia el inicio (o -1 si no existe)
# puede recibir índices opcionales de inicio y fin
print(frase1.rfind("Python"))         # 17 (última aparición en la cadena)
print(frase1.rfind("Python", 0, 20))  # 17 (limitada al rango, encuentra la segunda aparición)

print(frase2.rfind("Python"))         # 13 (única aparición)
print(frase2.rfind("Python", 0, 10))  # -1 (no aparece dentro del rango)


# .index(subcadena, inicio, fin): devuelve el índice de la primera aparición
# lanza ValueError si no encuentra la subcadena
print(frase1.index("Python"))         # 0 (primera aparición)
print(frase1.index("Python", 10))     # 17 (busca a partir del índice 10)

print(frase2.index("Python"))         # 13 (única aparición)
# print(frase2.index("java"))         # ValueError (no encontrada)


# .rindex(subcadena, inicio, fin): busca la subcadena desde el final hacia el inicio
# lanza ValueError si no encuentra la subcadena
print(frase1.rindex("Python"))         # 17 (última aparición en la cadena)
print(frase1.rindex("Python", 0, 20))  # 17 (limitada al rango, encuentra la segunda aparición)

print(frase2.rindex("Python"))         # 13 (única aparición)
# print(frase2.rindex("Python", 0, 10))  # ValueError (no encontrada dentro del rango)


# .count(subcadena, inicio, fin): cuenta cuántas veces aparece la subcadena
# sensible a mayúsculas/minúsculas, no modifica la cadena original
print(frase1.count("Python"))              # 2 (aparece dos veces)
print(frase1.count("python"))              # 0 (distingue mayúsculas/minúsculas)
print(frase1.count("Python", 0, 10))       # 1 (ejemplo con rango)

print(frase2.count("Python"))              # 1 (aparece una vez)
print(frase2.count("stefano"))             # 0 (distingue mayúsculas/minúsculas)
print(frase2.count("Python", 0, 10))       # 0 (ejemplo con rango)


# .replace(viejo, nuevo, cantidad_opcional): reemplaza todas las apariciones de la subcadena
# devuelve una nueva cadena, no modifica la original
# no lanza error si la subcadena no existe
print(frase1.replace("Python", "SQL"))        # "SQL es genial, SQL es poderoso!" (reemplaza todas)
print(frase1.replace("Python", "SQL", 1))     # "SQL es genial, Python es poderoso!" (solo la primera)

print(frase2.replace("Python", "SQL"))        # "Aprendiendo SQL desde 0 con Stefano."
print(frase2.replace("Python", "SQL", 1))     # "Aprendiendo SQL desde 0 con Stefano." (solo una vez)