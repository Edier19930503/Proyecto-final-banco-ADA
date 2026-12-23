
from database import conectar_bd


def cargar_datos_iniciales():

    nombres = [
        "Andres Felipe",
        "Maria Fernanda",
        "Carlos Alberto",
        "Laura Sofia",
        "Juan David",
        "Daniela",
        "Luis Fernando",
        "Camila Andrea",
        "Sebastian",
        "Valentina"
    ]

    apellidos = [
        "Garcia Lopez",
        "Rodriguez Perez",
        "Martinez Torres",
        "Hernandez Diaz",
        "Gonzalez Rojas"
    ]

    conexion = conectar_bd()
    cursor = conexion.cursor()

    clientes_creados = 0
    cuentas_creadas = 0


    for i in range(50):

        documento = str(100 + i)

        nombre = nombres[i % len(nombres)]
        apellido = apellidos[i // len(nombres)]

        # Datos especiales del primer cliente
        if i == 0:
            nombre = "Edier Genaro"
            apellido = "Ibarguen Valencia"

        telefono = str(3000 + i)
        correo = f"cliente{i + 1}@ejemplo.com"


        # Registrar cliente
        cursor.execute("""
            INSERT OR IGNORE INTO clientes
            (documento, nombres, apellidos, telefono, correo)
            VALUES (?, ?, ?, ?, ?)
        """, (documento, nombre, apellido, telefono, correo))

        if cursor.rowcount == 1:
            clientes_creados += 1

        # Consultar el ID del cliente
        cursor.execute("""
            SELECT id FROM clientes
            WHERE documento = ?
        """, (documento,))

        resultado = cursor.fetchone()

        if resultado is None:
            continue

        cliente_id = resultado[0]

        if i == 0:
            cursor.execute("""
                UPDATE clientes
                SET nombres = ?, apellidos = ?
                WHERE id = ?
            """, ("Edier Genaro", "Ibarguen Valencia", cliente_id))
        # Crear una cuenta por cliente
        numero_cuenta = str(2200 + i + 1)

        tipo = "AHORROS" if i % 2 == 0 else "CORRIENTE"

        saldo = 100000 + (i * 5000)

        cursor.execute("""
            INSERT OR IGNORE INTO cuentas
            (cliente_id, numero_cuenta, tipo, saldo)
            VALUES (?, ?, ?, ?)
        """, (cliente_id, numero_cuenta, tipo, saldo))

        if cursor.rowcount == 1:
            cuentas_creadas += 1

    conexion.commit()

    # Consultar cantidades totales
    cursor.execute("SELECT COUNT(*) FROM clientes")
    total_clientes = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM cuentas")
    total_cuentas = cursor.fetchone()[0]

    cursor.execute("""
        SELECT tipo, COUNT(*)
        FROM cuentas
        GROUP BY tipo
    """)

    resumen_tipos = cursor.fetchall()

    conexion.close()

    print("\n========== BANCO UV ==========")
    print("CARGA DE DATOS INICIALES")
    print("==============================")
    print(f"Clientes nuevos: {clientes_creados}")
    print(f"Cuentas nuevas: {cuentas_creadas}")
    print(f"Total de clientes: {total_clientes}")
    print(f"Total de cuentas: {total_cuentas}")

    print("\nTipos de cuentas:")

    for tipo, cantidad in resumen_tipos:
        print(f"{tipo}: {cantidad}")

    print("\nDatos cargados correctamente.")


if __name__ == "__main__":
    cargar_datos_iniciales()
