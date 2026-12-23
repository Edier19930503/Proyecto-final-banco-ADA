
from database import conectar_bd


class Nodo:
    """Representa un nodo de la lista doblemente enlazada."""

    def __init__(self, datos):
        self.datos = datos
        self.anterior = None
        self.siguiente = None


class ListaDoble:
    """Implementa una lista doblemente enlazada de clientes."""

    def __init__(self):
        self.cabeza = None
        self.cola = None
        self.tamano = 0

    def esta_vacia(self):
        return self.cabeza is None

    def insertar_final(self, datos):
        """Inserta un cliente al final de la lista."""

        nuevo = Nodo(datos)

        if self.esta_vacia():
            self.cabeza = nuevo
            self.cola = nuevo
        else:
            nuevo.anterior = self.cola
            self.cola.siguiente = nuevo
            self.cola = nuevo

        self.tamano += 1

    def buscar(self, documento):
        """Busca un cliente por su documento."""

        actual = self.cabeza

        while actual is not None:
            if actual.datos["documento"] == str(documento):
                return actual

            actual = actual.siguiente

        return None

    def eliminar(self, documento, confirmar=False):
        """Elimina un cliente solamente si existe confirmación."""

        if not confirmar:
            print("Eliminación cancelada. Se requiere confirmación.")
            return False

        nodo = self.buscar(documento)

        if nodo is None:
            print("Cliente no encontrado.")
            return False

        if nodo.anterior is not None:
            nodo.anterior.siguiente = nodo.siguiente
        else:
            self.cabeza = nodo.siguiente

        if nodo.siguiente is not None:
            nodo.siguiente.anterior = nodo.anterior
        else:
            self.cola = nodo.anterior

        self.tamano -= 1

        print("Cliente eliminado de la lista correctamente.")
        return True

    def recorrer_adelante(self):
        """Recorre desde la cabeza hasta la cola."""

        actual = self.cabeza

        print("\n--- RECORRIDO ADELANTE ---")

        while actual is not None:
            datos = actual.datos

            print(
                f"Documento: {datos['documento']} | "
                f"Nombre: {datos['nombres']} "
                f"{datos['apellidos']}"
            )

            actual = actual.siguiente

    def recorrer_atras(self):
        """Recorre desde la cola hasta la cabeza."""

        actual = self.cola

        print("\n--- RECORRIDO ATRAS ---")

        while actual is not None:
            datos = actual.datos

            print(
                f"Documento: {datos['documento']} | "
                f"Nombre: {datos['nombres']} "
                f"{datos['apellidos']}"
            )

            actual = actual.anterior

    def cargar_desde_bd(self):
        """Carga los clientes almacenados en SQLite."""

        conexion = conectar_bd()
        cursor = conexion.cursor()

        cursor.execute("""
            SELECT id, documento, nombres, apellidos,
                telefono, correo
            FROM clientes
            ORDER BY id
        """)

        registros = cursor.fetchall()
        conexion.close()

        # Reiniciar la lista antes de cargar los datos.
        self.cabeza = None
        self.cola = None
        self.tamano = 0

        for registro in registros:

            datos = {
                "id": registro[0],
                "documento": registro[1],
                "nombres": registro[2],
                "apellidos": registro[3],
                "telefono": registro[4],
                "correo": registro[5]
            }

            self.insertar_final(datos)

        print(f"\nSe cargaron {self.tamano} clientes desde SQLite.")

    def consultar_cliente(self, documento):
        """Consulta los datos del cliente y sus cuentas."""

        nodo = self.buscar(documento)

        if nodo is None:
            print("Cliente no encontrado.")
            return

        cliente = nodo.datos

        print("\n========== DATOS DEL CLIENTE ==========")
        print(f"Documento: {cliente['documento']}")
        print(f"Nombres: {cliente['nombres']}")
        print(f"Apellidos: {cliente['apellidos']}")
        print(f"Telefono: {cliente['telefono']}")
        print(f"Correo: {cliente['correo']}")

        conexion = conectar_bd()
        cursor = conexion.cursor()

        cursor.execute("""
            SELECT numero_cuenta, tipo, saldo
            FROM cuentas
            WHERE cliente_id = ?
        """, (cliente["id"],))

        cuentas = cursor.fetchall()
        conexion.close()

        print("\n========== CUENTAS BANCARIAS ==========")

        if not cuentas:
            print("El cliente no tiene cuentas registradas.")
        else:
            for cuenta in cuentas:
                print(f"Numero de cuenta: {cuenta[0]}")
                print(f"Tipo: {cuenta[1]}")
                print(f"Saldo: ${cuenta[2]:,}")
                print("--------------------------------------")


# Prueba del funcionamiento de la lista
if __name__ == "__main__":

    lista = ListaDoble()

    lista.cargar_desde_bd()

    lista.recorrer_adelante()
    lista.recorrer_atras()

    # Buscar un cliente
    cliente = lista.buscar("1000000001")

    if cliente is not None:
        print("\nCliente encontrado correctamente.")
        lista.consultar_cliente("1000000001")
    else:
        print("\nCliente no encontrado.")

    print(f"\nTotal de nodos: {lista.tamano}")
