
def merge_sort(clientes):
    """
    Ordena los clientes por apellidos y nombres
    utilizando el algoritmo Merge Sort.
    """
    if len(clientes) <= 1:
        return clientes

    medio = len(clientes) // 2

    izquierda = merge_sort(clientes[:medio])
    derecha = merge_sort(clientes[medio:])

    return mezclar(izquierda, derecha)


def mezclar(izquierda, derecha):
    resultado = []
    i = 0
    j = 0

    while i < len(izquierda) and j < len(derecha):
        clave_izquierda = (
            izquierda[i]["apellidos"].lower(),
            izquierda[i]["nombres"].lower()
        )

        clave_derecha = (
            derecha[j]["apellidos"].lower(),
            derecha[j]["nombres"].lower()
        )

        if clave_izquierda <= clave_derecha:
            resultado.append(izquierda[i])
            i += 1
        else:
            resultado.append(derecha[j])
            j += 1

    while i < len(izquierda):
        resultado.append(izquierda[i])
        i += 1

    while j < len(derecha):
        resultado.append(derecha[j])
        j += 1

    return resultado


def ordenar_clientes(lista):
    clientes = []
    actual = lista.cabeza

    while actual is not None:
        clientes.append(actual.datos)
        actual = actual.siguiente

    return merge_sort(clientes)
