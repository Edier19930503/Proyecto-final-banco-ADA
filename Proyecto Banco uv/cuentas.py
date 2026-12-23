
from database import conectar_bd


def registrar_cuenta(lista):
    print("\n========== REGISTRAR CUENTA ==========")

    documento = input("Documento del cliente: ").strip()
    cliente = lista.buscar(documento)

    if cliente is None:
        print("No existe un cliente con ese documento.")
        return

    print("\nTipos de cuenta:")
    print("1. AHORROS")
    print("2. CORRIENTE")

    opcion = input("Seleccione el tipo de cuenta: ").strip()

    if opcion == "1":
        tipo = "AHORROS"
    elif opcion == "2":
        tipo = "CORRIENTE"
    else:
        print("Tipo de cuenta incorrecto.")
        return

    numero_cuenta = input("Numero de cuenta: ").strip()

    if not numero_cuenta:
        print("El numero de cuenta es obligatorio.")
        return

    conexion = conectar_bd()
    cursor = conexion.cursor()

    try:
        cursor.execute("""
            INSERT INTO cuentas
            (cliente_id, numero_cuenta, tipo, saldo)
            VALUES (?, ?, ?, 0)
        """, (cliente.datos["id"], numero_cuenta, tipo))

        conexion.commit()
        print("\nCuenta registrada correctamente.")

    except Exception as error:
        conexion.rollback()
        print(f"Error al registrar la cuenta: {error}")

    finally:
        conexion.close()


def consultar_cuentas():
    print("\n========== CONSULTAR CUENTAS ==========")

    documento = input("Documento del cliente: ").strip()

    conexion = conectar_bd()
    cursor = conexion.cursor()

    cursor.execute("""
        SELECT clientes.nombres, clientes.apellidos,
            cuentas.numero_cuenta, cuentas.tipo, cuentas.saldo
        FROM clientes
        INNER JOIN cuentas ON clientes.id = cuentas.cliente_id
        WHERE clientes.documento = ?
    """, (documento,))

    resultados = cursor.fetchall()
    conexion.close()

    if not resultados:
        print("No se encontraron cuentas para ese cliente.")
        return

    print(f"\nCliente: {resultados[0][0]} {resultados[0][1]}")

    for cuenta in resultados:
        print("--------------------------------------")
        print(f"Numero de cuenta: {cuenta[2]}")
        print(f"Tipo: {cuenta[3]}")
        print(f"Saldo: ${cuenta[4]:,}")


def eliminar_cuenta():
    print("\n========== ELIMINAR CUENTA ==========")

    numero_cuenta = input("Numero de cuenta: ").strip()

    conexion = conectar_bd()
    cursor = conexion.cursor()

    cursor.execute("""
        SELECT numero_cuenta, tipo, saldo
        FROM cuentas
        WHERE numero_cuenta = ?
    """, (numero_cuenta,))

    cuenta = cursor.fetchone()

    if cuenta is None:
        print("Cuenta no encontrada.")
        conexion.close()
        return

    print("\nCuenta encontrada:")
    print(f"Numero: {cuenta[0]}")
    print(f"Tipo: {cuenta[1]}")
    print(f"Saldo: ${cuenta[2]:,}")

    confirmacion = input(
        "\n¿Esta seguro de eliminar esta cuenta? (s/n): "
    ).strip().lower()

    if confirmacion != "s":
        print("Eliminacion cancelada.")
        conexion.close()
        return

    try:
        cursor.execute("""
            DELETE FROM cuentas
            WHERE numero_cuenta = ?
        """, (numero_cuenta,))

        conexion.commit()
        print("Cuenta eliminada correctamente.")

    except Exception as error:
        conexion.rollback()
        print(f"Error al eliminar la cuenta: {error}")

    finally:
        conexion.close()
