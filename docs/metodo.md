# Método

Cómo se pasa de los datos de la NASA a un ranking de sitios.

## 1. Flujo de datos

```mermaid
flowchart TD
    S["data/sitios.csv<br/>6 sitios"] --> H
    S --> T
    H["src/horizons.py<br/>JPL Horizons: Sol y Tierra<br/>8 760 h × sitio"] --> J["Pandas<br/>tabla única por sitio y hora"]
    L["LRO LOLA<br/>LDEM_80S_80M.IMG"] --> T["src/relieve.py<br/>NumPy: horizonte por acimut"]
    T --> J
    J --> V["src/visibilidad.py<br/>NumPy: ¿Sol / Tierra visibles?"]
    V --> M["Pandas<br/>métricas por sitio y mes"]
    M --> G["Matplotlib<br/>figures/"]
    M --> R["Ranking y recomendación<br/>docs/resultados.md"]
```

## 2. Módulos y responsabilidades

```mermaid
flowchart LR
    subgraph src
        A["horizons.py<br/>parametros()<br/>descargar()<br/>leer()"]
        B["relieve.py<br/>cargar()<br/>a_pixel()<br/>horizonte()"]
        C["visibilidad.py<br/>visible()<br/>racha_mas_larga()<br/>resumen()"]
    end
    NB["notebooks/analisis.ipynb"] --> A
    NB --> B
    NB --> C
```

## 3. Horizonte de cada sitio (NumPy)

El horizonte es, para cada dirección, el ángulo más alto que ocupa el terreno visto desde el sitio.

```mermaid
flowchart LR
    A["Para cada acimut<br/>(720 direcciones, cada 0.5°)"] --> B["Avanzar en pasos de 80 m<br/>hasta ~150 km"]
    B --> C["Leer la altura h(d)<br/>del terreno"]
    C --> D["Ángulo de elevación<br/>con curvatura lunar"]
    D --> E["Horizonte = ángulo máximo"]
```

Ángulo del terreno a la distancia `d`:

```latex
\theta(d) = \operatorname{atan2}\left(h(d) - h_{sitio} - m - \frac{d^2}{2R},\; d\right)
```

- `h(d)`: altura del terreno a la distancia `d`.
- `h_sitio`: altura del sitio.
- `m`: altura de la antena o del panel (por ejemplo 2 m).
- `R`: radio lunar, 1 737.4 km. El término `d²/2R` corrige por la curvatura.

Resultado: un arreglo `horizonte[acimut]` por sitio. Todas las distancias de un acimut se calculan a la vez (vectorización).

### Conversión de coordenadas a píxel

Proyección polar estereográfica centrada en el polo sur:

```latex
r = 2R \tan\left(\frac{90^\circ + lat}{2}\right), \quad x = r \sin(lon), \quad y = r \cos(lon)
```

Columna y fila: `x / 80 m` y `y / 80 m`, desplazadas al centro de la imagen (píxel 3 800). Los signos y la orientación se confirman con el `.LBL`.

## 4. Visibilidad hora a hora

```mermaid
flowchart LR
    E["Elevación y acimut<br/>del Sol / Tierra"] --> I["np.interp:<br/>horizonte en ese acimut"]
    I --> Q{"¿elevación ><br/>horizonte?"}
    Q -- sí --> SI["visible = True"]
    Q -- no --> NO["visible = False"]
```

- **Sol:** mide ~0.53° de diámetro. Se puede calcular la fracción de disco visible con sus bordes (±0.27°).
- **Tierra:** mide ~1.9° vista desde la Luna. Mismo criterio con ±0.95°.
- El acimut es circular (0° = 360°): la interpolación debe tenerlo en cuenta.

## 5. Métricas por sitio (Pandas)

| Métrica | Cálculo |
|---|---|
| % de horas con luz | `df["sol_visible"].mean()` |
| % de horas con contacto | `df["tierra_visible"].mean()` |
| Horas con luz y contacto | `(df["sol_visible"] & df["tierra_visible"]).sum()` |
| Noche más larga (h) | racha máxima de horas sin Sol: `grupo = (df.sol_visible != df.sol_visible.shift()).cumsum()` y `groupby(grupo).size()` sobre las rachas sin Sol |
| Silencio más largo (h) | igual, con la Tierra |
| Resumen mensual | `df.resample("MS", on="fecha").mean()` |
| Ranking | ordenar por luz, contacto y noche más larga, con el criterio explícito |

## 6. Gráficas (Matplotlib)

| # | Gráfica | Archivo |
|---|---|---|
| 1 | Barras: % de luz y % de contacto por sitio | `figures/01_luz_contacto_por_sitio.png` |
| 2 | Mapa de calor sitio × mes: horas de luz | `figures/02_luz_por_mes.png` |
| 3 | Serie de tiempo de un sitio: elevación del Sol, de la Tierra y del horizonte | `figures/03_serie_<sitio>.png` |
| 4 | Gráfica polar: horizonte de cada sitio con la trayectoria del Sol | `figures/04_horizonte_<sitio>.png` |
| 5 | Mapa del relieve con los sitios marcados | `figures/05_relieve.png` |

Cada gráfica lleva un título con la conclusión, ejes con unidades y la fuente de los datos.

## 7. Supuestos y limitaciones

- Las coordenadas de las regiones Artemis son aproximadas.
- El relieve tiene 80 m por píxel: no se ven rocas ni detalles menores.
- No se considera comunicación por satélites de apoyo.
- Se analiza un solo año (2027), igual para todos los sitios.
