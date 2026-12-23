
import math


def busqueda_lineal(lista, documento):
    """
    Busca un cliente recorriendo la lista doblemente enlazada.
    Retorna el cliente encontrado y la cantidad de pasos.
    """
    actual = lista.cabeza
    pasos = 0

    while actual is not None:
        pasos += 1

        if actual.datos["documento"] == str(documento):
            return actual.datos, pasos

        actual = actual.siguiente

    return None, pasos


def crear_arreglo_ordenado(lista):
    """
    Convierte los clientes de la lista en un arreglo
    ordenado por documento.
    """
    clientes = []
    actual = lista.cabeza

    while actual is not None:
        clientes.append(actual.datos)
        actual = actual.siguiente

    return sorted(clientes, key=lambda cliente: cliente["documento"])


def busqueda_binaria(arreglo, documento):
    """
    Busca un documento en un arreglo ordenado.
    Retorna el cliente encontrado y la cantidad de pasos.
    """
    izquierda = 0
    derecha = len(arreglo) - 1
    pasos = 0

    documento = str(documento)

    while izquierda <= derecha:
        medio = (izquierda + derecha) // 2
        pasos += 1

        documento_actual = arreglo[medio]["documento"]

        if documento_actual == documento:
            return arreglo[medio], pasos

        elif documento < documento_actual:
            derecha = medio - 1

        else:
            izquierda = medio + 1

    return None, pasos


def comparar_busquedas(lista, documento):
    """
    Ejecuta las dos búsquedas y compara sus pasos.
    """
    arreglo = crear_arreglo_ordenado(lista)

    resultado_lineal, pasos_lineal = busqueda_lineal(
        lista, documento
    )

    resultado_binaria, pasos_binaria = busqueda_binaria(
        arreglo, documento
    )

    n = len(arreglo)

    print("\n========== COMPARACION DE BUSQUEDAS ==========")
    print(f"Cantidad de clientes: {n}")
    print(f"Documento buscado: {documento}")

    print("\n--- BUSQUEDA LINEAL ---")
    print(f"Resultado: {'Encontrado' if resultado_lineal else 'No encontrado'}")
    print(f"Pasos realizados: {pasos_lineal}")

    print("\n--- BUSQUEDA BINARIA ---")
    print(f"Resultado: {'Encontrado' if resultado_binaria else 'No encontrado'}")
    print(f"Pasos realizados: {pasos_binaria}")

    print("\n--- REFERENCIA TEORICA ---")
    print(f"n = {n}")
    print(f"log2(n) = {math.log2(n):.2f}")

    if resultado_lineal and resultado_binaria:
        print("\nAmbas busquedas encontraron el mismo documento.")
    elif resultado_lineal is None and resultado_binaria is None:
        print("\nAmbas busquedas confirmaron que no existe el documento.")
    else:
        print("\nSe presento una diferencia entre los resultados.")
