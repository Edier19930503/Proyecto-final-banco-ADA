
from lista_doble import ListaDoble
from busquedas import comparar_busquedas

lista = ListaDoble()
lista.cargar_desde_bd()

while True:
    print("\n===== PRUEBAS DE BUSQUEDA - BANCO UV =====")
    print("1. Buscar cliente y comparar algoritmos")
    print("0. Salir")

    opcion = input("Seleccione una opcion: ").strip()

    if opcion == "1":
        documento = input("Ingrese el documento que desea buscar: ").strip()

        if documento:
            comparar_busquedas(lista, documento)
        else:
            print("Debe ingresar un documento.")

    elif opcion == "0":
        print("Finalizando pruebas.")
        break

    else:
        print("Opcion incorrecta.")
