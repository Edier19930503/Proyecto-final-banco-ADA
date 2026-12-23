# Proyecto-final-banco-ADA
Proyecto final banco ADA
# Banco UV
### Proyecto final – Análisis y Diseño de Algoritmos (ADA)

**Estudiante:** Edier Genaro Ibarguen Valencia  
**Programa:** Tecnología en Desarrollo de Software  
**Universidad:** Universidad del Valle – Sede Zarzal

---

## 1. ¿De qué trata el proyecto?

Banco UV es un programa que desarrollé en Python como parte del proyecto final de la asignatura Análisis y Diseño de Algoritmos.

La idea principal es crear un sistema sencillo que permita administrar clientes y cuentas bancarias, guardando su información en una base de datos para poder consultarla y modificarla cuando sea necesario.

Durante el desarrollo también puse en práctica varios temas vistos en clase, como las listas doblemente enlazadas, los algoritmos de búsqueda, los métodos de ordenamiento y el análisis de la complejidad de los algoritmos.

## 2. Herramientas utilizadas

Para desarrollar el proyecto utilicé las siguientes herramientas:

- **Python:** lenguaje utilizado para programar el sistema.
- **SQLite:** base de datos donde se almacena la información.
- **Visual Studio Code:** editor utilizado para escribir y ejecutar el código.
- **CSV:** formato utilizado para guardar los resultados del ordenamiento y las pruebas.

## 3. ¿Qué permite hacer el programa?

El programa cuenta con un menú principal desde el cual se pueden realizar diferentes operaciones:

- Registrar nuevos clientes y consultar sus datos.
- Eliminar clientes solicitando una confirmación.
- Registrar cuentas bancarias y consultar la información de las cuentas.
- Eliminar cuentas con confirmación previa.
- Realizar depósitos y retiros de dinero.
- Consultar el historial de movimientos de una cuenta.
- Mostrar los clientes hacia adelante y hacia atrás.
- Comparar los resultados de la búsqueda lineal y la búsqueda binaria.
- Ordenar los clientes utilizando Merge Sort.
- Exportar la información ordenada a un archivo CSV.

## 4. Estructuras de datos y algoritmos

Uno de los objetivos del proyecto fue aplicar los conceptos de algoritmos y estructuras de datos que hemos trabajado durante la asignatura.

**Lista doblemente enlazada**

Utilicé una lista doblemente enlazada para almacenar temporalmente los clientes en memoria. Esta estructura permite recorrer los registros en ambas direcciones, desde el primero hasta el último y viceversa.

**Búsqueda lineal**

Este método revisa los clientes uno por uno hasta encontrar el documento solicitado o terminar de recorrer la lista.

Su complejidad en el peor caso es O(n), porque puede necesitar revisar todos los elementos.

**Búsqueda binaria**

Para este algoritmo se utiliza un arreglo ordenado por documento. A diferencia de la búsqueda lineal, va reduciendo el espacio de búsqueda a la mitad en cada paso.

Su complejidad es O(log n), por lo que necesita menos pasos cuando se trabaja con cantidades mayores de datos.

**Merge Sort**

También implementé Merge Sort para ordenar los clientes por apellidos y nombres. Este algoritmo divide la información en partes más pequeñas, las ordena y después las une nuevamente.

Su complejidad temporal es Θ(n log n).

La recurrencia utilizada para analizarlo es:

T(n) = 2T(n/2) + Θ(n)

Aplicando el Teorema Maestro se obtiene:

- a = 2
- b = 2
- k = 1
- α = log₂(2) = 1

Como α = k, corresponde al segundo caso del Teorema Maestro.

## 5. Base de datos

Para guardar la información utilicé SQLite. La base de datos está organizada en tres tablas:

- **clientes:** contiene los documentos, nombres, apellidos, teléfonos y correos.
- **cuentas:** almacena los números de cuenta, el tipo de cuenta y los saldos.
- **movimientos:** registra las operaciones de depósito y retiro.

De esta manera, la información permanece guardada aunque se cierre el programa.

## 6. Organización de los archivos

El proyecto está organizado de la siguiente manera:

```text
proyecto_banco_uv/
│
├── database.py
├── datos_iniciales.py
├── lista_doble.py
├── clientes.py
├── cuentas.py
├── busquedas.py
├── ordenamiento.py
├── movimientos.py
├── main.py
│
├── db/
│   └── banco.db
│
├── salida/
│   ├── clientes_ordenados.csv
│   └── rendimiento_busquedas.csv
│
└── informes/
```

Cada archivo Python tiene una responsabilidad específica, lo que facilita entender el funcionamiento del programa y realizar modificaciones cuando sea necesario.

## 7. ¿Cómo ejecutar el programa?

Para ejecutar Banco UV se necesita tener Python 3 instalado. El proyecto utiliza SQLite mediante el módulo `sqlite3`, incluido en Python, por lo que no requiere instalar bibliotecas adicionales.

**En Windows:**

1. Abrir la carpeta `proyecto_banco_uv` en Visual Studio Code.
2. Comprobar que Python esté instalado desde la terminal con `py --version`.
3. Abrir el archivo `main.py`.
4. Seleccionar **Run Python File** o ejecutar `py main.py` desde la carpeta del proyecto.

**En macOS:**

1. Abrir la carpeta del proyecto en Visual Studio Code.
2. Comprobar Python con `python3 --version`.
3. Abrir `main.py` y seleccionar **Run Python File** o ejecutar `python3 main.py` desde la carpeta del proyecto.

**Base de datos:**

El proyecto incluye la base de datos `db/banco.db`, que contiene las tablas y los registros utilizados en las pruebas. No es necesario ejecutar nuevamente `datos_iniciales.py` para iniciar el programa.

Al ejecutar `main.py` aparecerá el menú principal, desde el cual se pueden utilizar las funcionalidades del sistema. Los archivos CSV generados se almacenan en la carpeta `salida`.

## 8. Resultados obtenidos

Durante las pruebas realizadas se verificó el funcionamiento de las principales opciones del programa.

Se trabajó con una base de datos de clientes y se comprobó el recorrido de la lista doblemente enlazada en ambas direcciones. También se compararon los pasos realizados por la búsqueda lineal y la búsqueda binaria.

En una de las pruebas con 51 clientes, la búsqueda lineal necesitó 51 pasos para confirmar que un documento no existía, mientras que la búsqueda binaria necesitó solamente 6 pasos.

También se comprobó que Merge Sort ordenara los clientes y que la información pudiera exportarse correctamente a un archivo CSV.

Como funcionalidad adicional, se implementaron los depósitos, retiros y el historial de movimientos.

## 9. Reflexión final

El desarrollo de Banco UV me permitió llevar a la práctica varios de los conocimientos adquiridos durante la asignatura. A medida que fui construyendo el programa, pude comprender mejor cómo funcionan las estructuras de datos y por qué es importante analizar la eficiencia de los algoritmos.

También aprendí a organizar un proyecto por módulos, conectar Python con una base de datos SQLite y realizar pruebas para comprobar que cada funcionalidad trabajara correctamente.

Aunque se trata de un sistema sencillo, considero que fue una buena oportunidad para aplicar lo aprendido y entender cómo se pueden combinar diferentes estructuras de datos y algoritmos para resolver un problema práctico.
