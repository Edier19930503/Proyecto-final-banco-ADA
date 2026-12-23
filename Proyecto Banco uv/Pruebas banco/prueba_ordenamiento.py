
import csv
from pathlib import Path

from lista_doble import ListaDoble
from ordenamiento import ordenar_clientes


lista = ListaDoble()
lista.cargar_desde_bd()

clientes_ordenados = ordenar_clientes(lista)

print("\n========== CLIENTES ORDENADOS ==========")

for cliente in clientes_ordenados:
    print(
        f"{cliente['apellidos']} | "
        f"{cliente['nombres']} | "
        f"{cliente['documento']}"
    )

BASE_DIR = Path(__file__).resolve().parent
SALIDA_DIR = BASE_DIR / "salida"
SALIDA_DIR.mkdir(exist_ok=True)

archivo_csv = SALIDA_DIR / "clientes_ordenados.csv"

with open(archivo_csv, "w", newline="", encoding="utf-8-sig") as archivo:
    campos = ["id", "documento", "nombres", "apellidos", "telefono", "correo"]

    escritor = csv.DictWriter(archivo, fieldnames=campos)
    escritor.writeheader()
    escritor.writerows(clientes_ordenados)

print("\nOrdenamiento realizado correctamente.")
print(f"Archivo CSV generado: {archivo_csv}")
print(f"Total de clientes ordenados: {len(clientes_ordenados)}")
