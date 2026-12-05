# Manual de inicio

Pasos para instalar el proyecto, conseguir los datos y correr el análisis.

## 1. Requisitos

| Requisito | Versión | Comprobar |
|---|---|---|
| Python | 3.10 o superior | `python3 --version` |
| Git | cualquiera reciente | `git --version` |
| Espacio en disco | ~300 MB (el relieve de LOLA ocupa ~115 MB) | |
| Internet | para descargar los datos de la NASA | |

## 2. Clonar el repositorio

```bash
git clone git@github.com:ifigueroa065/earthrise-polo-sur-lunar.git
cd earthrise-polo-sur-lunar
```

## 3. Entorno de Python

```bash
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

Comprobar:

```bash
python -c "import pandas, numpy, matplotlib; print('ok')"
```

## 4. Datos

### 4.1 Sitios

Ya incluidos en `data/sitios.csv`. Ver [datos.md](datos.md).

### 4.2 Efemérides de JPL Horizons

Se descargan con `src/horizons.py`: un archivo por sitio y por cuerpo (Sol y Tierra), guardado en `data/raw/` como `<sitio>_<cuerpo>.csv`. Son 12 archivos de 8 760 filas cada uno. Una vez descargados no se vuelven a pedir.

### 4.3 Relieve LRO LOLA

1. Descargar `LDEM_80S_80M.IMG` y `LDEM_80S_80M.LBL` desde [PDS Geosciences](https://pds-geosciences.wustl.edu/missions/lro/lola.htm) (espejo: https://imbrium.mit.edu/DATA/LOLA_GDR/POLAR/IMG/).
2. Guardar los dos archivos en `data/raw/`.
3. Leer el `.LBL` antes de programar: trae el factor de escala, el desplazamiento y los parámetros de la proyección.

Estos archivos no se versionan (están en `.gitignore`) y se descargan por separado.

## 5. Correr el análisis

```bash
jupyter notebook notebooks/analisis.ipynb
```

Ejecutar las celdas en orden (**Kernel → Restart & Run All**). El cuaderno:

1. Lee los sitios.
2. Descarga o lee las efemérides.
3. Carga el relieve y calcula el horizonte de cada sitio.
4. Marca hora a hora si el Sol y la Tierra son visibles.
5. Calcula las métricas y el ranking.
6. Guarda tablas en `data/processed/` y gráficas en `figures/`.

## 6. Problemas comunes

| Síntoma | Causa probable | Solución |
|---|---|---|
| `ModuleNotFoundError: pandas` | Entorno virtual sin activar | `source .venv/bin/activate` y `pip install -r requirements.txt` |
| El relieve se ve volteado o desplazado | Orientación de la proyección | Revisar signos y centro de la imagen en el `.LBL` |
| Resultados muy distintos entre sitios cercanos | Convención de acimut | Confirmar que el acimut se mide desde el norte hacia el este |
