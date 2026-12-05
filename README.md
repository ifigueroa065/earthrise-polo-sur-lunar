# Earthrise · Selección de sitios de alunizaje en el polo sur lunar

Selección de sitios de alunizaje en el polo sur lunar según luz solar y contacto con la Tierra, con datos abiertos de la NASA (JPL Horizons y LRO LOLA).

Proyecto final del módulo de Python · Samsung Innovation Campus · Equipo **Earthrise**.

| | |
|---|---|
| **Estado** | En desarrollo |
| **Herramientas** | Python 3.10+ · Pandas · NumPy · Matplotlib · Requests · Jupyter · Git/GitHub |
| **Datos** | NASA JPL Horizons (efemérides) · LRO LOLA `LDEM_80S_80M` (relieve) |
| **Empezar** | [Manual de inicio](docs/manual-de-inicio.md) |

---

## El problema

En el polo sur lunar el Sol no sube más de unos 1.5° sobre el horizonte y la Tierra se mantiene cerca de él. El relieve (cráteres y montañas) puede tapar los dos:

- **Sin Sol** no hay energía para los paneles y la batería tiene que aguantar la noche.
- **Sin la Tierra a la vista** no hay comunicación por radio directa; hace falta un satélite de apoyo.

El programa Artemis de la NASA tiene como destino esta región, así que elegir sitio y fecha requiere medir ambas cosas.

## Qué calcula el proyecto

Para cada sitio candidato y cada hora de un año (8 760 horas):

1. La posición del Sol y de la Tierra vistos desde el sitio (acimut y elevación).
2. El horizonte real que forma el relieve alrededor del sitio, en cada dirección.
3. Si el Sol y la Tierra quedan por encima de ese horizonte.

Con eso se resume, por sitio y por mes:

| Métrica | Para qué sirve |
|---|---|
| Horas de luz al año (%) | Energía para paneles solares |
| Horas de contacto con la Tierra (%) | Radio directa, sin satélites |
| Horas con luz y contacto a la vez | Ventanas útiles para operar |
| Noche más larga (h) | Lo que debe aguantar la batería |
| Silencio más largo (h) | Tiempo máximo sin comunicación directa |

## Flujo de datos

```mermaid
flowchart LR
    H["NASA JPL Horizons<br/>Sol y Tierra, hora a hora"] --> P1["Pandas<br/>tabla por sitio y hora"]
    L["LRO LOLA<br/>relieve 80 m/píxel"] --> N1["NumPy<br/>horizonte de cada sitio"]
    N1 --> P1
    P1 --> N2["NumPy<br/>¿Sol / Tierra sobre el horizonte?"]
    N2 --> P2["Pandas<br/>resumen por sitio y mes"]
    P2 --> M["Matplotlib<br/>gráficas y mapas"]
    M --> R["Ranking de sitios<br/>y recomendación"]
```

El detalle de cada paso está en [docs/metodo.md](docs/metodo.md).

## Herramientas utilizadas

| Herramienta | Uso en el proyecto |
|---|---|
| **Python 3.10+** | Lenguaje de todo el análisis |
| **Pandas** | Carga de los CSV de Horizons, conversión de fechas, unión de tablas, resúmenes por sitio y por mes, ranking |
| **NumPy** | Lectura del relieve binario de LOLA, cálculo vectorizado del horizonte, comparación con la altura del Sol y la Tierra |
| **Matplotlib** | Gráficas de barras, mapas de calor, series de tiempo, gráficas polares del horizonte y mapas del relieve |
| **Requests** | Descarga de efemérides desde la API de JPL Horizons |
| **Jupyter Notebook** | Análisis de inicio a fin en `notebooks/analisis.ipynb` |
| **Git y GitHub** | Control de versiones |

Detalle de las funciones usadas: [docs/herramientas.md](docs/herramientas.md).

## Estructura del repositorio

```
.
├── README.md                 # este documento
├── requirements.txt          # librerías de Python
├── data/
│   ├── sitios.csv            # sitios a analizar
│   ├── raw/                  # datos descargados (Horizons, LOLA); LOLA no se sube
│   └── processed/            # tablas por sitio y resúmenes
├── src/
│   ├── horizons.py           # descarga y lectura de efemérides
│   ├── relieve.py            # lectura de LOLA y cálculo del horizonte
│   └── visibilidad.py        # visible / no visible por hora y métricas
├── notebooks/
│   └── analisis.ipynb        # análisis de inicio a fin
├── figures/                  # gráficas exportadas
└── docs/
    ├── manual-de-inicio.md   # instalación, datos y ejecución
    ├── datos.md              # fuentes, formatos y sitios
    ├── metodo.md             # cálculo paso a paso y diagramas
    ├── herramientas.md       # herramientas y métodos usados
    ├── resultados.md         # resultados (se llena al correr el análisis)
    └── retos.md              # retos y cómo se resolvieron
```

## Inicio rápido

```bash
git clone git@github.com:ifigueroa065/earthrise-polo-sur-lunar.git
cd earthrise-polo-sur-lunar
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
jupyter notebook notebooks/analisis.ipynb
```

Pasos completos, incluida la descarga de datos: [docs/manual-de-inicio.md](docs/manual-de-inicio.md).

## Resultados

En [docs/resultados.md](docs/resultados.md); gráficas en `figures/`.

## Alcance

- **Incluye:** los sitios de [data/sitios.csv](data/sitios.csv), un año completo hora a hora (2027), luz solar, contacto con la Tierra y noche más larga.
- **No incluye:** diseño de la nave, costos de la misión ni comunicación por satélites de apoyo.

## Autores

- Cristian Noé Axpuac Aspuac
- Marlon Isaí Figueroa Farfán

## Créditos de datos

- NASA/JPL, *Horizons System*. https://ssd.jpl.nasa.gov/horizons/
- Smith, D. E. et al., *Lunar Orbiter Laser Altimeter (LOLA) Gridded Data Records*, NASA Planetary Data System. https://pds-geosciences.wustl.edu/missions/lro/lola.htm
