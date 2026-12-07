# Constante de Planck con diodos LED

*[English below](#english)*

Ajuste de la tensión umbral de los LED frente a 1/λ para obtener la constante de Planck. Se puede trabajar en **MATLAB** o en **Python**.

**Carpetas:** elija la de MATLAB o la de Python; las dos hacen lo mismo.
- `matlab/`: los programas de MATLAB (en `matlab/en/`, con los comentarios en inglés).
- `python/`: los mismos programas en Python, como archivos `.py` y como cuadernos de Jupyter `.ipynb` (en `python/en/`, con los comentarios en inglés), y `requirements.txt` con las librerías.

**Descargar:** botón verde «Code» → «Download ZIP» y descomprima la carpeta.

## Opción 1: MATLAB (carpeta `matlab/`)

| Archivo | Para qué |
|---|---|
| `matlab/ajuste_planck.m` | Ajusta V0 = m/λ + b y calcula h = m·e/c con su incertidumbre. Lleva datos de ejemplo: sustitúyalos por los suyos. Es el código del guion. |
| `matlab/en/planck_fit.m` | La misma versión con los comentarios en inglés. |

**Necesita:** MATLAB con *Statistics and Machine Learning Toolbox* (usa `fitlm`).

## Opción 2: Python (carpeta `python/`, sin MATLAB)

| Archivo | Para qué |
|---|---|
| `python/ajuste_planck.py` y `.ipynb` | El mismo ajuste, con `scipy.stats.linregress` en lugar de `fitlm`. |
| `python/en/` | Las mismas versiones con los comentarios en inglés. |

**Librerías** (`python/requirements.txt`): numpy, scipy, matplotlib y jupyter.

**Instalación (una vez):**
1. Instale Python 3.9 o posterior. Lo más sencillo es [Anaconda](https://www.anaconda.com/download), que ya trae casi todo; también vale Python de [python.org](https://www.python.org/downloads/).
2. Abra una terminal (en Windows, *Anaconda Prompt*), entre en la carpeta `python/` del repositorio e instale las librerías:
   ```
   pip install -r requirements.txt
   ```

**Uso:** los archivos `.py` se ejecutan con `python archivo.py` desde la carpeta `python/`. Los cuadernos `.ipynb` se abren con Jupyter (`jupyter notebook` o `jupyter lab` en la carpeta `python/`), con VS Code o subiéndolos a Google Colab; se ejecutan celda a celda (Mayús + Intro).

---

Física Experimental III · Grado en Física · Universidad de Castilla-La Mancha (Toledo). El guion completo de la práctica está en el Campus Virtual.

<a id="english"></a>
# English: Planck's Constant with LEDs

Fit of the LED threshold voltage against 1/λ to obtain Planck's constant. You can work in **MATLAB** or in **Python**.

**Folders:** choose the MATLAB one or the Python one; both do the same.
- `matlab/`: the MATLAB programs (in `matlab/en/`, with comments in English).
- `python/`: the same programs in Python, as `.py` files and as Jupyter notebooks `.ipynb` (in `python/en/`, with comments in English), and `requirements.txt` with the libraries.

**Download:** green “Code” button → “Download ZIP” and unzip the folder.

## Option 1: MATLAB (`matlab/` folder)

| File | Purpose |
|---|---|
| `matlab/en/planck_fit.m` | Fits V0 = m/λ + b and computes h = m·e/c with its uncertainty. It contains sample data: replace them with your own. This is the code in the lab script. |
| `matlab/ajuste_planck.m` | Spanish version. |

**Requires:** MATLAB with the *Statistics and Machine Learning Toolbox* (it uses `fitlm`).

## Option 2: Python (`python/` folder, without MATLAB)

| File | Purpose |
|---|---|
| `python/en/planck_fit.py` and `.ipynb` | The same fit, with `scipy.stats.linregress` instead of `fitlm`. |
| `python/` | Spanish versions. |

**Libraries** (`python/requirements.txt`): numpy, scipy, matplotlib and jupyter.

**Installation (once):**
1. Install Python 3.9 or later. The easiest option is [Anaconda](https://www.anaconda.com/download), which already includes almost everything; Python from [python.org](https://www.python.org/downloads/) also works.
2. Open a terminal (on Windows, *Anaconda Prompt*), go into the `python/` folder of the repository and install the libraries:
   ```
   pip install -r requirements.txt
   ```

**Usage:** the `.py` files run with `python file.py` from the `python/` folder. The `.ipynb` notebooks open with Jupyter (`jupyter notebook` or `jupyter lab` in the `python/` folder), with VS Code or by uploading them to Google Colab; run them cell by cell (Shift + Enter).

---

Experimental Physics III · BSc in Physics · University of Castilla-La Mancha (Toledo). The full lab script is on the Virtual Campus.
