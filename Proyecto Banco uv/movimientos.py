
from database import conectar_bd


def depositar():
    print("\n========== REALIZAR DEPOSITO ==========")

    numero_cuenta = input("Numero de cuenta: ").strip()

    try:
        monto = int(input("Valor a depositar: "))
    except ValueError:
        print("Debe ingresar un valor numerico.")
        return

    if monto <= 0:
        print("El deposito debe ser mayor que cero.")
        return

    conexion = conectar_bd()
    cursor = conexion.cursor()

    try:
        cursor.execute("""
            SELECT id, saldo
            FROM cuentas
            WHERE numero_cuenta = ?
        """, (numero_cuenta,))

        cuenta = cursor.fetchone()

        if cuenta is None:
            print("Cuenta no encontrada.")
            return

        cuenta_id, saldo_actual = cuenta
        nuevo_saldo = saldo_actual + monto

        cursor.execute("""
            UPDATE cuentas
            SET saldo = ?
            WHERE id = ?
        """, (nuevo_saldo, cuenta_id))

        cursor.execute("""
            INSERT INTO movimientos
            (cuenta_id, tipo, monto, descripcion)
            VALUES (?, 'DEPOSITO', ?, 'Deposito realizado')
        """, (cuenta_id, monto))

        conexion.commit()

        print("\nDeposito realizado correctamente.")
        print(f"Saldo anterior: ${saldo_actual:,}")
        print(f"Valor depositado: ${monto:,}")
        print(f"Nuevo saldo: ${nuevo_saldo:,}")

    except Exception as error:
        conexion.rollback()
        print(f"Error al realizar el deposito: {error}")

    finally:
        conexion.close()


def retirar():
    print("\n========== REALIZAR RETIRO ==========")

    numero_cuenta = input("Numero de cuenta: ").strip()

    try:
        monto = int(input("Valor a retirar: "))
    except ValueError:
        print("Debe ingresar un valor numerico.")
        return

    if monto <= 0:
        print("El retiro debe ser mayor que cero.")
        return

    conexion = conectar_bd()
    cursor = conexion.cursor()

    try:
        cursor.execute("""
            SELECT id, saldo
            FROM cuentas
            WHERE numero_cuenta = ?
        """, (numero_cuenta,))

        cuenta = cursor.fetchone()

        if cuenta is None:
            print("Cuenta no encontrada.")
            return

        cuenta_id, saldo_actual = cuenta

        if monto > saldo_actual:
            print("Saldo insuficiente para realizar el retiro.")
            return

        nuevo_saldo = saldo_actual - monto

        cursor.execute("""
            UPDATE cuentas
            SET saldo = ?
            WHERE id = ?
        """, (nuevo_saldo, cuenta_id))

        cursor.execute("""
            INSERT INTO movimientos
            (cuenta_id, tipo, monto, descripcion)
            VALUES (?, 'RETIRO', ?, 'Retiro realizado')
        """, (cuenta_id, monto))

        conexion.commit()

        print("\nRetiro realizado correctamente.")
        print(f"Saldo anterior: ${saldo_actual:,}")
        print(f"Valor retirado: ${monto:,}")
        print(f"Nuevo saldo: ${nuevo_saldo:,}")

    except Exception as error:
        conexion.rollback()
        print(f"Error al realizar el retiro: {error}")

    finally:
        conexion.close()


def consultar_historial():
    print("\n========== HISTORIAL DE MOVIMIENTOS ==========")

    numero_cuenta = input("Numero de cuenta: ").strip()

    conexion = conectar_bd()
    cursor = conexion.cursor()

    try:
        cursor.execute("""
            SELECT movimientos.tipo,
                   movimientos.monto,
                   movimientos.fecha,
                   movimientos.descripcion
            FROM movimientos
            INNER JOIN cuentas
                ON movimientos.cuenta_id = cuentas.id
            WHERE cuentas.numero_cuenta = ?
            ORDER BY movimientos.id
        """, (numero_cuenta,))

        movimientos = cursor.fetchall()

        if not movimientos:
            print("No se encontraron movimientos para esta cuenta.")
            return

        print("\nHistorial de la cuenta:", numero_cuenta)

        for tipo, monto, fecha, descripcion in movimientos:
            print("-----------------------------------")
            print("Tipo:", tipo)
            print(f"Monto: ${monto:,}")
            print("Fecha:", fecha)
            print("Descripcion:", descripcion)

        print("-----------------------------------")

    except Exception as error:
        print(f"Error al consultar el historial: {error}")

    finally:
        conexion.close()
