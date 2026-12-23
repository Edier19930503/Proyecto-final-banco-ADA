
from lista_doble import ListaDoble
from cuentas import (
    registrar_cuenta,
    consultar_cuentas,
    eliminar_cuenta
)

lista = ListaDoble()
lista.cargar_desde_bd()

while True:
    print("\n===== PRUEBA DE CUENTAS BANCO UV =====")
    print("1. Registrar cuenta")
    print("2. Consultar cuentas")
    print("3. Eliminar cuenta")
    print("0. Salir")

    opcion = input("Seleccione una opcion: ").strip()

    if opcion == "1":
        registrar_cuenta(lista)

    elif opcion == "2":
        consultar_cuentas()

    elif opcion == "3":
        eliminar_cuenta()

    elif opcion == "0":
        print("Finalizando prueba.")
        break

    else:
        print("Opcion incorrecta.")
