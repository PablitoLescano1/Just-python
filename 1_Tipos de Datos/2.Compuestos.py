# tipos de datos compuestos:


# listas: una lista son todos los datos que se encuentren dentro de corchetes []
    # Mutable → puedes agregar, eliminar o modificar elementos.
    # Puede contener datos de diferentes tipos en la misma lista.
    # Admite elementos repetidos.
    # Se pueden obtener sublistas con slicing.
    # Se pueden anidar listas dentro de otras listas.

mi_lista = ["Stefano", 170, 170, 0.0, True, [], True]
print(mi_lista[0])  # Accede al primer elemento


print()


# tuplas: una tupla son todos los datos que se encuentren dentro de paréntesis ()
    # Inmutable → no se pueden modificar, agregar o eliminar elementos después de su creación.
    # Puede contener elementos de diferentes tipos.
    # Admite elementos repetidos.
    # Se pueden concatenar tuplas con + (pero siempre generan una nueva tupla, nunca modifican las originales).
    # Si tiene un solo elemento, debe llevar una coma final: (5,)

mi_tupla = ("Stefano", 170, 170, 0.0, True, [], True)


print()


# conjuntos: un conjunto son todos los datos que se encuentren dentro de llaves {}
    # No permite duplicados → los elementos repetidos se eliminan automáticamente.
    # No tiene orden ni índices → no se accede con [] como en listas.
    # Mutable → se pueden agregar o eliminar elementos, pero no modificarlos directamente.
    # Permite solo tipos de datos inmutables como elementos (enteros, strings, tuplas…), pero no listas ni otros sets.
    # Para crear un conjunto vacío se usa set(), no {} ({} crea un diccionario vacío).

mi_conjunto = {"Stefano", 170, 0.0, True}
conjunto_vacio = set()


print()


# diccionarios: son todos los datos clave:valor dentro de llaves {}
    # Es una colección de pares clave:valor.
    # Las claves deben ser inmutables (strings, números, tuplas inmutables).
    # Los valores pueden ser de cualquier tipo (incluso listas, otros diccionarios, etc.).
    # No permite claves duplicadas → si se repite una clave, se reemplaza el valor.
    # Es mutable → se pueden agregar, eliminar o modificar pares.
    # Acceso con diccionario[clave].

mi_diccionario = {
    "nombre": "Stefano",
    "apellido": "Bertone",
    "altura": 170,
    "peso": 70,
    "boludo?": True
}

print(mi_diccionario["nombre"])  # Accede al valor asociado a la clave