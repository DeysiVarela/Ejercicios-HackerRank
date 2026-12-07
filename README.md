# Parcial de Estructuras de Datos — Ejercicios HackerRank

Repositorio con la solución de dos ejercicios de **HackerRank** correspondientes al parcial de **Estructuras de Datos**, implementados en **Python** con lectura por entrada estándar (`stdin`) para su ejecución y prueba local.

---

## Video explicativo

- **Enlace al video:** [Ver video explicativo aquí](https://drive.google.com/file/d/1GQ85qx-F9px9RZNbF12T6hjolmkBeqd4/view?usp=sharing)

---

## Estructura del repositorio

```text
Ejercicios-HackerRank/
├── README.md                  # Requisitos, comandos de ejecución y enlace al video
├── 01_height_binary_tree/
│   └── solution.py            # Solución: Tree: Height of a Binary Tree
└── 02_jesse_and_cookies/
    └── solution.py            # Solución: Jesse and Cookies
```

---

## Requisitos

- **Python 3.8** o superior.
- No se requieren librerías externas (solo módulos de la biblioteca estándar de Python, como `heapq`).

Puedes verificar tu versión de Python con:

```bash
python --version
```

---

## Clonar el repositorio

```bash
git clone https://github.com/DeysiVarela/Ejercicios-HackerRank.git
cd Ejercicios-HackerRank
```

---

## Ejercicios y comandos de ejecución

### 1. Tree: Height of a Binary Tree

- **Archivo:** `01_height_binary_tree/solution.py`
- **Descripción:** Calcula la altura de un árbol binario de búsqueda (número de aristas en el camino más largo desde la raíz hasta una hoja; un árbol de un solo nodo tiene altura `0`).
- **Complejidad:**
  - **Tiempo:** `O(n)` — recorre cada nodo del árbol una vez.
  - **Espacio:** `O(h)` — pila de recursión, donde `h` es la altura del árbol (`O(log n)` balanceado, `O(n)` en el peor caso).

#### Ejecución local

```bash
python 01_height_binary_tree/solution.py
```

También puedes pasar la entrada desde un archivo o por tubería:

**PowerShell (Windows):**
```powershell
@"
7
3 5 2 1 4 6 7
"@ | python 01_height_binary_tree/solution.py
```

**Linux / macOS (Bash):**
```bash
python3 01_height_binary_tree/solution.py <<EOF
7
3 5 2 1 4 6 7
EOF
```

#### Ejemplo de entrada y salida

**Entrada (`stdin`):**
```text
7
3 5 2 1 4 6 7
```

**Salida esperada (`stdout`):**
```text
3
```

---

### 2. Jesse and Cookies

- **Archivo:** `02_jesse_and_cookies/solution.py`
- **Descripción:** Dada una lista de galletas con niveles de dulzura y un umbral mínimo `k`, combina repetidamente las dos galletas menos dulces usando la fórmula `1 * menor + 2 * segunda_menor` (utilizando un *Min-Heap* / cola de prioridad) hasta que todas tengan dulzura `>= k`. Devuelve el número mínimo de operaciones o `-1` si no es posible.
- **Complejidad:**
  - **Tiempo:** `O(n log n)` — construcción del heap `O(n)` y hasta `n - 1` extracciones/inserciones de costo `O(log n)`.
  - **Espacio:** `O(n)` — almacenamiento del heap.

#### Ejecución local

```bash
python 02_jesse_and_cookies/solution.py
```

**PowerShell (Windows):**
```powershell
@"
6 7
1 2 3 9 10 12
"@ | python 02_jesse_and_cookies/solution.py
```

**Linux / macOS (Bash):**
```bash
python3 02_jesse_and_cookies/solution.py <<EOF
6 7
1 2 3 9 10 12
EOF
```

#### Ejemplo de entrada y salida

**Entrada (`stdin`):**
```text
6 7
1 2 3 9 10 12
```

**Salida esperada (`stdout`):**
```text
2
```

---

## Informe de Análisis de Complejidad Computacional

**Asignatura:** Estructuras de Datos  
**Evaluación:** Examen Práctico (50%)

### 1. Ejercicio 1: Tree: Height of a Binary Tree

- **Subdominio:** Trees (Árboles Binarios)
- **Estrategia utilizada:** Recorrido en profundidad (DFS) mediante recursión.

#### 1.1. Análisis de Complejidad Temporal: $O(n)$

Sea $n$ el número total de nodos en el árbol binario:

- **Caso base (`root is None`):** Evalúa una condición y retorna `-1` en tiempo constante $O(1)$.
- **Llamadas recursivas:** Para determinar la altura total (medida en número de aristas desde la raíz hasta la hoja más profunda), el algoritmo debe explorar tanto el subárbol izquierdo como el subárbol derecho de cada nodo, ya que un árbol binario general no está ordenado por altura.
- **Ecuación de recurrencia:** Cada nodo es visitado exactamente una vez, realizando operaciones de tiempo constante (`max` y suma `+ 1`) en cada visita:

$$T(n) = T(k) + T(n - k - 1) + O(1)$$

donde $k$ es la cantidad de nodos en el subárbol izquierdo. Al sumar el costo constante de los $n$ nodos y las $n + 1$ referencias nulas (`None`), el tiempo total es:

$$T(n) = O(n)$$

- **Mejor caso, caso promedio y peor caso:** Siempre es $\Theta(n)$, ya que es obligatorio recorrer todos los nodos para garantizar que no exista una rama más profunda.

#### 1.2. Análisis de Complejidad Espacial: $O(h)$

El algoritmo no utiliza estructuras de datos auxiliares adicionales, pero consume memoria en la **pila de llamadas (Call Stack)** debido a la recursión:

- Sea $h$ la altura del árbol, la profundidad máxima de llamadas simultáneas en la pila es $h + 1$, lo que equivale a $O(h)$.
- **Mejor caso (Árbol binario balanceado):** La altura es $h = \lfloor \log_2 n \rfloor$, por lo que la complejidad espacial es $O(\log n)$.
- **Peor caso (Árbol degenerado o sesgado tipo lista enlazada):** Cada nodo tiene un único hijo, por lo que $h = n - 1$ y la complejidad espacial escala a $O(n)$.

---

### 2. Ejercicio 2: Jesse and Cookies

- **Subdominio:** Heaps (Colas de Prioridad)
- **Estrategia utilizada:** Montículo mínimo (*Min-Heap*) mediante la librería `heapq`.

#### 2.1. Análisis de Complejidad Temporal: $O(n \log n)$

Sea $n$ la cantidad inicial de galletas en el arreglo $A$:

1. **Construcción del Min-Heap (`heapq.heapify(A)`):** Reorganiza los $n$ elementos del arreglo in-place para cumplir la propiedad de montículo mínimo (mediante *sift-down* desde el último nodo interno hasta la raíz). Esta fase tiene un costo lineal de **$O(n)$**.
2. **Ciclo de combinación (`while`):**
   - En cada iteración se extraen las dos galletas de menor dulzura mediante `heappop` (dos operaciones de $O(\log n)$ cada una) y se inserta una nueva galleta combinada mediante `heappush` (una operación de $O(\log n)$).
   - El costo por iteración es $3 \cdot O(\log n) = O(\log n)$.
   - Dado que cada iteración reduce el tamaño del heap en $1$ elemento (se extraen $2$, se inserta $1$), el ciclo se ejecuta como máximo $n - 1$ veces en el peor escenario.
3. **Cálculo total:**

$$T(n) = O(n) + (n - 1) \cdot O(\log n) = O(n \log n)$$

- **Mejor caso:** Si la galleta mínima inicial ya cumple $A[0] \ge k$, el ciclo no se ejecuta y el costo se reduce a la construcción del heap: $\Omega(n)$.
- **Peor caso:** Todas las galletas deben combinarse hasta quedar una sola (o alcanzar $k$ en el último paso), tomando $O(n \log n)$.

#### 2.2. Análisis de Complejidad Espacial: $O(n)$

- **Espacio total:** $O(n)$ para almacenar el arreglo de $n$ enteros que representa el árbol binario completo del *Min-Heap*.
- **Espacio auxiliar:** $O(1)$, ya que `heapify`, `heappop` y `heappush` operan directamente sobre la lista de entrada modificando sus índices en memoria sin instanciar arreglos adicionales.

---

### 3. Tabla Resumen de Resultados

| Ejercicio | Estructura de Datos | Complejidad Temporal (Peor Caso) | Complejidad Espacial |
| --- | --- | --- | --- |
| **Tree: Height of a Binary Tree** | Árbol Binario (DFS Recursivo) | $O(n)$ | $O(h)$ — hasta $O(n)$ |
| **Jesse and Cookies** | Min-Heap (`heapq`) | $O(n \log n)$ | $O(n)$ total / $O(1)$ auxiliar |

---

## Autora

- **Deysi Varela** — [GitHub](https://github.com/DeysiVarela)
