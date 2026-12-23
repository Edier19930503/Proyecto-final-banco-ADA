
import csv
from pathlib import Path

from database import crear_tablas
from lista_doble import ListaDoble

from clientes import (
    registrar_cliente,
    consultar_cliente,
    eliminar_cliente
)

from cuentas import (
    registrar_cuenta,
    consultar_cuentas,
    eliminar_cuenta
)

from busquedas import comparar_busquedas
from ordenamiento import ordenar_clientes

from movimientos import (
    depositar,
    retirar,
    consultar_historial
)


def exportar_clientes(lista):
    clientes = ordenar_clientes(lista)

    base_dir = Path(__file__).resolve().parent
    salida_dir = base_dir / "salida"
    salida_dir.mkdir(exist_ok=True)

    archivo_csv = salida_dir / "clientes_ordenados.csv"

    with open(
        archivo_csv,
        "w",
        newline="",
        encoding="utf-8-sig"
    ) as archivo:

        campos = [
            "id",
            "documento",
            "nombres",
            "apellidos",
            "telefono",
            "correo"
        ]

        escritor = csv.DictWriter(
            archivo,
            fieldnames=campos
        )

        escritor.writeheader()
        escritor.writerows(clientes)

    print("\nClientes ordenados correctamente.")
    print(f"Total de clientes: {len(clientes)}")
    print(f"Archivo generado: {archivo_csv}")


def menu_principal():

    crear_tablas()

    lista = ListaDoble()
    lista.cargar_desde_bd()

    while True:

        print("\n====================================")
        print("          BANCO UV")
        print("====================================")
        print("1. Registrar cliente")
        print("2. Consultar cliente")
        print("3. Eliminar cliente")
        print("4. Registrar cuenta")
        print("5. Consultar cuentas")
        print("6. Eliminar cuenta")
        print("7. Comparar busquedas")
        print("8. Ordenar clientes y exportar CSV")
        print("9. Realizar deposito")
        print("10. Realizar retiro")
        print("11. Consultar historial de movimientos")
        print("12. Mostrar clientes hacia adelante")
        print("13. Mostrar clientes hacia atras")
        print("14. Mostrar cantidad de clientes")
        print("0. Salir")
        print("====================================")

        opcion = input("Seleccione una opcion: ").strip()

        if opcion == "1":
            registrar_cliente(lista)

        elif opcion == "2":
            consultar_cliente(lista)

        elif opcion == "3":
            eliminar_cliente(lista)

        elif opcion == "4":
            registrar_cuenta(lista)

        elif opcion == "5":
            consultar_cuentas()

        elif opcion == "6":
            eliminar_cuenta()

        elif opcion == "7":
            documento = input(
                "Ingrese el documento que desea buscar: "
            ).strip()

            if documento:
                comparar_busquedas(lista, documento)
            else:
                print("Debe ingresar un documento.")

        elif opcion == "8":
            exportar_clientes(lista)

        elif opcion == "9":
            depositar()

        elif opcion == "10":
            retirar()

        elif opcion == "11":
            consultar_historial()

        elif opcion == "12":
            lista.recorrer_adelante()

        elif opcion == "13":
            lista.recorrer_atras()

        elif opcion == "14":
            print(
                f"\nTotal de clientes: {lista.tamano}"
            )

        elif opcion == "0":
            print("\nGracias por utilizar Banco UV.")
            break

        else:
            print("\nOpcion incorrecta. Intente nuevamente.")


if __name__ == "__main__":
    menu_principal()
