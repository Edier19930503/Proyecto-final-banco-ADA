
import sqlite3
import shutil
from pathlib import Path
from datetime import datetime

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "db" / "banco.db"


def migrar_documentos():

    if not DB_PATH.exists():
        print("No se encontró la base de datos.")
        return

    conexion = sqlite3.connect(DB_PATH)
    cursor = conexion.cursor()

    try:
        cursor.execute("""
            SELECT id, documento, nombres, apellidos
            FROM clientes
            ORDER BY id
        """)

        clientes = cursor.fetchall()

        if len(clientes) != 51:
            print(f"Se encontraron {len(clientes)} clientes.")
            print("La migración requiere exactamente 51.")
            print("No se realizó ningún cambio.")
            return

        if clientes[0][2] != "Edier Genaro":
            print("El primer cliente no es Edier Genaro.")
            print("Se cancela la migración por seguridad.")
            return

        if clientes[1][2] != "Maria Fernanda":
            print("El segundo cliente no es Maria Fernanda.")
            print("Se cancela la migración por seguridad.")
            return

        print("\n====== REVISIÓN DE CÉDULAS ======\n")

        for i, cliente in enumerate(clientes):
            nuevo_documento = str(100 + i)

            print(
                f"{cliente[2]} {cliente[3]} | "
                f"Actual: {cliente[1]} | "
                f"Nueva: {nuevo_documento}"
            )

        print("\nSe asignarán las cédulas del 100 al 150.")
        print("Los clientes se organizan por su ID actual.")

        confirmacion = input(
            "\n¿Deseas continuar con la migración? (s/n): "
        ).strip().lower()

        if confirmacion != "s":
            print("\nMigración cancelada. No se modificó nada.")
            return

        # Crear copia de seguridad
        fecha = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_path = (
            DB_PATH.parent /
            f"banco_antes_migracion_{fecha}.db"
        )

        conexion.commit()
        conexion.close()

        shutil.copy2(DB_PATH, backup_path)

        conexion = sqlite3.connect(DB_PATH)
        cursor = conexion.cursor()
        cursor.execute("PRAGMA foreign_keys = ON")

        # Primera fase: documentos temporales únicos
        for cliente in clientes:
            cliente_id = cliente[0]
            documento_temporal = f"TEMP_MIGRACION_{cliente_id}"

            cursor.execute("""
                UPDATE clientes
                SET documento = ?
                WHERE id = ?
            """, (documento_temporal, cliente_id))

        # Segunda fase: asignar documentos definitivos
        for i, cliente in enumerate(clientes):
            cliente_id = cliente[0]
            nuevo_documento = str(100 + i)

            cursor.execute("""
                UPDATE clientes
                SET documento = ?
                WHERE id = ?
            """, (nuevo_documento, cliente_id))

        conexion.commit()

        print("\n====== MIGRACIÓN EXITOSA ======")
        print("Clientes actualizados:", len(clientes))
        print("Primera cédula: 100")
        print("Última cédula: 150")
        print("Copia de seguridad:", backup_path.name)

    except Exception as error:
        conexion.rollback()
        print("\nError durante la migración:", error)
        print("Se revirtieron los cambios.")

    finally:
        conexion.close()


if __name__ == "__main__":
    migrar_documentos()
