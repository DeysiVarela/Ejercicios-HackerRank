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

## Autora

- **Deysi Varela** — [GitHub](https://github.com/DeysiVarela)
