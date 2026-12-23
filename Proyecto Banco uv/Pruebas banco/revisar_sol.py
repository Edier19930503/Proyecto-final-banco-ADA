
from database import conectar_bd

conexion = conectar_bd()
cursor = conexion.cursor()

cursor.execute("""
    SELECT id, documento, nombres, apellidos
    FROM clientes
    WHERE documento = '12345'
""")

cliente = cursor.fetchone()

if cliente is None:
    print("No se encontró el cliente de prueba.")
else:
    cliente_id, documento, nombres, apellidos = cliente

    print("\nCLIENTE ENCONTRADO")
    print("Nombre:", nombres, apellidos)
    print("Documento:", documento)
    print("ID:", cliente_id)

    cursor.execute("""
        SELECT id, numero_cuenta, tipo, saldo
        FROM cuentas
        WHERE cliente_id = ?
    """, (cliente_id,))

    cuentas = cursor.fetchall()

    print("\nCUENTAS ASOCIADAS:")

    if not cuentas:
        print("No tiene cuentas.")
    else:
        for cuenta in cuentas:
            print(cuenta)

            cursor.execute("""
                SELECT id, tipo, monto, fecha, descripcion
                FROM movimientos
                WHERE cuenta_id = ?
            """, (cuenta[0],))

            movimientos = cursor.fetchall()

            print("Movimientos:", movimientos)

conexion.close()
