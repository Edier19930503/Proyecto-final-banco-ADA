
from movimientos import depositar, retirar, consultar_historial

while True:
    print("\n===== MOVIMIENTOS BANCO UV =====")
    print("1. Depositar")
    print("2. Retirar")
    print("3. Consultar historial")
    print("0. Salir")

    opcion = input("Seleccione una opcion: ").strip()

    if opcion == "1":
        depositar()

    elif opcion == "2":
        retirar()

    elif opcion == "3":
        consultar_historial()

    elif opcion == "0":
        print("Finalizando pruebas.")
        break

    else:
        print("Opcion incorrecta.")
