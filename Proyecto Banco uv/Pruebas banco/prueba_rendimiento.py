
import csv
import math
from pathlib import Path

from lista_doble import ListaDoble
from busquedas import busqueda_lineal, busqueda_binaria, crear_arreglo_ordenado


# Cargar clientes desde SQLite
lista_original = ListaDoble()
lista_original.cargar_desde_bd()

# Crear arreglo ordenado
arreglo_completo = crear_arreglo_ordenado(lista_original)

# Cantidades que vamos a evaluar
cantidades = [10, 20, 30, 40, 50]

# Documento que no existe
documento_prueba = "99999999"

resultados = []

print("\n========== PRUEBAS DE RENDIMIENTO ==========")
print("Caso evaluado: documento no existente")
print("--------------------------------------------")

for n in cantidades:

    # Tomar los primeros n clientes
    clientes = arreglo_completo[:n]

    # Crear una lista doble con esos clientes
    lista_prueba = ListaDoble()

    for cliente in clientes:
        lista_prueba.insertar_final(cliente)

    # Preparar arreglo para búsqueda binaria
    arreglo = clientes

    # Ejecutar búsqueda lineal
    resultado_lineal, pasos_lineal = busqueda_lineal(
        lista_prueba, documento_prueba
    )

    # Ejecutar búsqueda binaria
    resultado_binaria, pasos_binaria = busqueda_binaria(
        arreglo, documento_prueba
    )

    logaritmo = math.log2(n)

    print(f"\nn = {n}")
    print(f"Busqueda lineal: {pasos_lineal} pasos")
    print(f"Referencia lineal (n): {n}")
    print(f"Busqueda binaria: {pasos_binaria} pasos")
    print(f"Referencia binaria (log2 n): {logaritmo:.2f}")

    resultados.append({
        "n": n,
        "pasos_lineal": pasos_lineal,
        "referencia_n": n,
        "pasos_binaria": pasos_binaria,
        "referencia_log2_n": round(logaritmo, 2)
    })


# Exportar resultados a CSV
BASE_DIR = Path(__file__).resolve().parent
SALIDA_DIR = BASE_DIR / "salida"
SALIDA_DIR.mkdir(exist_ok=True)

archivo_csv = SALIDA_DIR / "rendimiento_busquedas.csv"

with open(archivo_csv, "w", newline="", encoding="utf-8-sig") as archivo:
    campos = [
        "n",
        "pasos_lineal",
        "referencia_n",
        "pasos_binaria",
        "referencia_log2_n"
    ]

    escritor = csv.DictWriter(archivo, fieldnames=campos)
    escritor.writeheader()
    escritor.writerows(resultados)

print("\n============================================")
print("Pruebas de rendimiento finalizadas.")
print(f"Resultados guardados en: {archivo_csv}")
