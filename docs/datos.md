# Datos

Todas las fuentes son abiertas y gratuitas.

## 1. Sitios analizados

Archivo: [`data/sitios.csv`](../data/sitios.csv). Coordenadas selenográficas: latitud sur negativa, longitud este. Los marcados «aprox.» son puntos representativos de regiones candidatas, no coordenadas oficiales.

| id | Sitio | Tipo | Lat | Lon | Nota |
|---|---|---|---|---|---|
| polo-sur | Polo sur | Referencia | -89.99 | 0.0 | |
| shackleton-cresta | Cresta Shackleton–de Gerlache | Artemis III (candidata) | -89.45 | -137.3 | aprox. |
| de-gerlache-borde | Borde de de Gerlache | Artemis III (candidata) | -88.7 | -68.0 | aprox. |
| malapert-macizo | Macizo Malapert | Artemis III (candidata) | -86.0 | 2.7 | aprox. |
| im2-mons-mouton | IM-2 Athena · Mons Mouton | CLPS 2025 | -84.7906 | 29.1957 | |
| im1-odysseus | IM-1 Odysseus · Malapert A | CLPS 2024 | -80.13 | 1.44 | |

Todos están al sur de 80°S, dentro del modelo de relieve `LDEM_80S_80M`.

## 2. Posición del Sol y la Tierra · NASA JPL Horizons

| Campo | Valor |
|---|---|
| Sitio web | https://ssd.jpl.nasa.gov/horizons/ |
| API | `https://ssd.jpl.nasa.gov/api/horizons.api` |
| Cuerpos | Sol (`10`) y Tierra (`399`) |
| Observador | Superficie lunar (`coord@301`), coordenadas de cada sitio |
| Periodo | 2027-01-01 a 2028-01-01, cada hora |
| Cantidad pedida | `QUANTITIES='4'`: acimut y elevación aparentes |
| Tamaño | 8 760 filas por sitio y cuerpo · 12 archivos |
| Destino | `data/raw/<sitio>_<cuerpo>.csv` |

Parámetros del pedido:

```
format=text
COMMAND='10'                 # '399' para la Tierra
CENTER='coord@301'           # 301 = Luna
COORD_TYPE='GEODETIC'
SITE_COORD='<lon_E>,<lat>,<alt_km>'
MAKE_EPHEM='YES'
EPHEM_TYPE='OBSERVER'
START_TIME='2027-01-01'
STOP_TIME='2028-01-01'
STEP_SIZE='1 h'
QUANTITIES='4'
CSV_FORMAT='YES'
```

Verificar en la respuesta:

- Convención de acimut: desde el norte, hacia el este.
- La elevación debe ser geométrica (la Luna no tiene atmósfera, no hay refracción).
- El mismo año para todos los sitios.

## 3. Relieve · LRO LOLA

| Campo | Valor |
|---|---|
| Producto | `LDEM_80S_80M` |
| Instrumento | Lunar Orbiter Laser Altimeter, a bordo de Lunar Reconnaissance Orbiter |
| Cobertura | Al sur de 80°S |
| Resolución | 80 m por píxel |
| Formato | `.IMG` binario, enteros de 16 bits, 7 600 × 7 600 píxeles (~115 MB) + `.LBL` descriptivo |
| Proyección | Polar estereográfica centrada en el polo sur |
| Radio de referencia | 1 737.4 km |
| Fuente | [PDS Geosciences · LOLA](https://pds-geosciences.wustl.edu/missions/lro/lola.htm) |

Lectura con NumPy:

```python
import numpy as np
relieve = np.fromfile("data/raw/LDEM_80S_80M.IMG", dtype="<i2").reshape(7600, 7600)
```

La altura real se obtiene con el factor de escala y el desplazamiento que indica el `.LBL`.

## Citas

- NASA/JPL, *Horizons System*. https://ssd.jpl.nasa.gov/horizons/
- Smith, D. E. et al., *Lunar Orbiter Laser Altimeter (LOLA) Gridded Data Records*, NASA Planetary Data System.
