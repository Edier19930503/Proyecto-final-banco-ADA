
from lista_doble import ListaDoble
from clientes import registrar_cliente, consultar_cliente, eliminar_cliente

lista = ListaDoble()

lista.cargar_desde_bd()

while True:

    print("\n===== PRUEBA DE CLIENTES =====")
    print("1. Registrar cliente")
    print("2. Consultar cliente")
    print("3. Eliminar cliente")
    print("4. Mostrar cantidad de clientes")
    print("0. Salir")

    opcion = input("Seleccione una opcion: ")

    if opcion == "1":
        registrar_cliente(lista)

    elif opcion == "2":
        consultar_cliente(lista)

    elif opcion == "3":
        eliminar_cliente(lista)

    elif opcion == "4":
        print(f"Clientes en la lista: {lista.tamano}")

    elif opcion == "0":
        print("Finalizando prueba.")
        break

    else:
        print("Opcion incorrecta.")
