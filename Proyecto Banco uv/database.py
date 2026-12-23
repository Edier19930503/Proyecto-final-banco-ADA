
import sqlite3
from pathlib import Path

# Rutas del proyecto
BASE_DIR = Path(__file__).resolve().parent
DB_DIR = BASE_DIR / "db"
DB_PATH = DB_DIR / "banco.db"


def conectar_bd():
    """Establece la conexión con la base de datos."""
    DB_DIR.mkdir(exist_ok=True)

    conexion = sqlite3.connect(DB_PATH)
    conexion.execute("PRAGMA foreign_keys = ON")

    return conexion


def crear_tablas():
    """Crea las tablas necesarias del banco."""

    conexion = conectar_bd()
    cursor = conexion.cursor()

    # Tabla de clientes
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS clientes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            documento TEXT NOT NULL UNIQUE,
            nombres TEXT NOT NULL,
            apellidos TEXT NOT NULL,
            telefono TEXT,
            correo TEXT
        )
    """)

    # Tabla de cuentas
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS cuentas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            cliente_id INTEGER NOT NULL,
            numero_cuenta TEXT NOT NULL UNIQUE,
            tipo TEXT NOT NULL
                CHECK(tipo IN ('AHORROS', 'CORRIENTE')),
            saldo INTEGER NOT NULL DEFAULT 0
                CHECK(saldo >= 0),

            FOREIGN KEY (cliente_id)
                REFERENCES clientes(id)
                ON DELETE CASCADE
        )
    """)

    # Tabla de movimientos (punto adicional)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS movimientos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            cuenta_id INTEGER NOT NULL,
            tipo TEXT NOT NULL
                CHECK(tipo IN ('DEPOSITO', 'RETIRO')),
            monto INTEGER NOT NULL CHECK(monto > 0),
            fecha TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
            descripcion TEXT,

            FOREIGN KEY (cuenta_id)
                REFERENCES cuentas(id)
                ON DELETE CASCADE
        )
    """)

    conexion.commit()
    conexion.close()

    print("Base de datos creada correctamente.")
    print("Tablas creadas: clientes, cuentas y movimientos.")


if __name__ == "__main__":
    crear_tablas()
