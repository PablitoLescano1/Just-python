# Los métodos de formato y alineación sirven para dar estilo visual al texto.

frase1 = ". Hola Mundo ."
frase2 = "Hola\tPython\tIA"


# .capitalize(): convierte únicamente la primera letra de toda la cadena en mayúscula y el resto en minúsculas.
print(frase1.capitalize())  # . hola mundo .
print(frase2.capitalize())  # Hola	python	ia


# .title(): convierte la primera letra de cada palabra de la cadena en mayúscula y el resto en minúsculas.
print(frase1.title())  # . Hola Mundo .
print(frase2.title())  # Hola	Python	Ia


# .upper(): convierte todo a mayúsculas.
print(frase1.upper())  # . HOLA MUNDO .
print(frase2.upper())  # HOLA	PYTHON	IA


# .lower(): convierte todo a minúsculas.
print(frase1.lower())  # . hola mundo .
print(frase2.lower())  # hola	python	ia


# .casefold(): convierte todo a minúsculas de una manera más universal.
print(frase1.casefold())  # . hola mundo .
print(frase2.casefold())  # hola	python	ia


# .swapcase(): invierte mayúsculas y minúsculas.
print(frase1.swapcase())  # . hOLA mUNDO .
print(frase2.swapcase())  # hOLA	pYTHON	ia


# .center(ancho, relleno): centra el texto.
# Calcula cuántos caracteres faltan para llegar al ancho total.
# (Si el ancho es menor o igual al largo de la cadena, no cambia nada)
# Reparte los espacios (o caracteres de relleno) a la izquierda y derecha.
# Si el total es impar, el espacio extra va a la derecha.
print(frase1.center(20))        # '   . Hola Mundo .   '
print(frase1.center(20, '_'))   # '___ . Hola Mundo .___'
print(frase1.center(-10))       # '. Hola Mundo .'

print(frase2.center(20))        # '   Hola	Python	IA   '
print(frase2.center(20, '_'))   # '___Hola	Python	IA___'
print(frase2.center(-10))       # 'Hola	Python	IA'


# .ljust(ancho, relleno): justifica el texto a la izquierda.
# Si el ancho es mayor que el largo del texto, agrega relleno a la derecha.
# Si el ancho es menor o igual, devuelve el texto original sin cambios.
print(frase1.ljust(20))         # '. Hola Mundo .      '
print(frase1.ljust(20, '_'))    # '. Hola Mundo .______'
print(frase1.ljust(10))         # '. Hola Mundo .'

print(frase2.ljust(20))         # 'Hola	Python	IA      '
print(frase2.ljust(20, '_'))    # 'Hola	Python	IA______'
print(frase2.ljust(10))         # 'Hola	Python	IA'


# .rjust(ancho, relleno): justifica el texto a la derecha.
# Si el ancho es mayor que el largo del texto, agrega el relleno a la izquierda.
# Si el ancho es menor o igual, devuelve el texto sin cambios.
print(frase1.rjust(20))         # '      . Hola Mundo .'
print(frase1.rjust(20, '_'))    # '______. Hola Mundo .'
print(frase1.rjust(10))         # '. Hola Mundo .'

print(frase2.rjust(20))         # '      Hola	Python	IA'
print(frase2.rjust(20, '_'))    # '______Hola	Python	IA'
print(frase2.rjust(10))         # 'Hola	Python	IA'


# .zfill(ancho): rellena con ceros a la izquierda.
# Si la cadena ya tiene la longitud indicada o es más larga, no cambia.
# Si tiene un signo (+ o -), zfill() coloca los ceros después del signo.
print(frase1.zfill(20))         # '000000. Hola Mundo .'
print(frase1.zfill(10))         # '. Hola Mundo .'

print(frase2.zfill(20))         # '000000Hola	Python	IA'
print(frase2.zfill(10))         # 'Hola	Python	IA'


# .expandtabs(tabsize=8): cambia las tabulaciones (\t) por espacios.
# Por defecto cada tabulación equivale a 8 espacios, pero puede modificarse con el argumento "tabsize".
print(frase1.expandtabs())      # '. Hola Mundo .' (sin cambio, ya que no hay tabulaciones)
print(frase2.expandtabs())      # 'Hola    Python  IA'
print(frase2.expandtabs(4))     # 'Hola    Python  IA'
print(frase2.expandtabs(12))    # 'Hola        Python      IA'