
from database import conectar_bd


def registrar_cliente(lista):
    """Registra un cliente en SQLite y en la lista doble."""

    print("\n========== REGISTRAR CLIENTE ==========")

    documento = input("Documento: ").strip()
    nombres = input("Nombres: ").strip()
    apellidos = input("Apellidos: ").strip()
    telefono = input("Telefono: ").strip()
    correo = input("Correo: ").strip()

    if not all([documento, nombres, apellidos]):
        print("Documento, nombres y apellidos son obligatorios.")
        return

    if lista.buscar(documento) is not None:
        print("Ya existe un cliente con ese documento.")
        return

    conexion = conectar_bd()
    cursor = conexion.cursor()

    try:
        cursor.execute("""
            INSERT INTO clientes
            (documento, nombres, apellidos, telefono, correo)
            VALUES (?, ?, ?, ?, ?)
        """, (documento, nombres, apellidos, telefono, correo))

        cliente_id = cursor.lastrowid
        conexion.commit()

        datos = {
            "id": cliente_id,
            "documento": documento,
            "nombres": nombres,
            "apellidos": apellidos,
            "telefono": telefono,
            "correo": correo
        }

        lista.insertar_final(datos)

        print("\nCliente registrado correctamente.")

    except Exception as error:
        conexion.rollback()
        print(f"Error al registrar cliente: {error}")

    finally:
        conexion.close()


def consultar_cliente(lista):
    """Consulta un cliente por su documento."""

    print("\n========== CONSULTAR CLIENTE ==========")

    documento = input("Ingrese el documento: ").strip()

    lista.consultar_cliente(documento)


def eliminar_cliente(lista):
    """Elimina un cliente de SQLite y de la lista doble."""

    print("\n========== ELIMINAR CLIENTE ==========")

    documento = input("Documento del cliente: ").strip()

    nodo = lista.buscar(documento)

    if nodo is None:
        print("Cliente no encontrado.")
        return

    print("\nCliente encontrado:")
    print(f"Nombre: {nodo.datos['nombres']} {nodo.datos['apellidos']}")
    print(f"Documento: {nodo.datos['documento']}")

    confirmacion = input(
        "\n¿Esta seguro de eliminar este cliente? (s/n): "
    ).strip().lower()

    if confirmacion != "s":
        print("Eliminacion cancelada.")
        return

    conexion = conectar_bd()
    cursor = conexion.cursor()

    try:
        cursor.execute("""
            DELETE FROM clientes
            WHERE documento = ?
        """, (documento,))

        if cursor.rowcount == 0:
            conexion.rollback()
            print("No se pudo eliminar el cliente.")
            return

        conexion.commit()

        lista.eliminar(documento, confirmar=True)

        print("Cliente eliminado de la base de datos.")

    except Exception as error:
        conexion.rollback()
        print(f"Error al eliminar cliente: {error}")

    finally:
        conexion.close()
