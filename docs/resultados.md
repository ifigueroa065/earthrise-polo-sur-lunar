# Resultados

> **Estado: pendiente.** Se completa al ejecutar `notebooks/analisis.ipynb` con los datos de la NASA.

## 1. Resumen por sitio

Periodo: 2027-01-01 a 2028-01-01, cada hora (8 760 h).

| Sitio | Luz (%) | Contacto con la Tierra (%) | Luz y contacto (h) | Noche más larga (h) | Silencio más largo (h) |
|---|---|---|---|---|---|
| Polo sur | | | | | |
| Cresta Shackleton–de Gerlache | | | | | |
| Borde de de Gerlache | | | | | |
| Macizo Malapert | | | | | |
| IM-2 · Mons Mouton | | | | | |
| IM-1 · Malapert A | | | | | |

Tabla completa: `data/processed/resumen_sitios.csv`.

## 2. Gráficas

| # | Gráfica | Archivo |
|---|---|---|
| 1 | % de luz y % de contacto por sitio | `figures/01_luz_contacto_por_sitio.png` |
| 2 | Horas de luz por sitio y mes | `figures/02_luz_por_mes.png` |
| 3 | Elevación del Sol, la Tierra y el horizonte en un sitio | `figures/03_serie_<sitio>.png` |
| 4 | Horizonte de cada sitio con la trayectoria del Sol | `figures/04_horizonte_<sitio>.png` |
| 5 | Relieve con los sitios marcados | `figures/05_relieve.png` |

Para mostrar una gráfica aquí: `![Título](../figures/01_luz_contacto_por_sitio.png)`.

## 3. Ranking

Criterio: _(definir y escribir aquí, por ejemplo: más horas de luz y contacto a la vez, desempate por noche más corta)._

| Puesto | Sitio | Motivo |
|---|---|---|
| 1 | | |
| 2 | | |
| 3 | | |

## 4. Recomendación

_(Qué sitio y qué meses, con su número.)_

## 5. Cómo se validaron

- Revisión de la convención de acimut y de la proyección del relieve con el `.LBL`.
- Comparación entre sitios cercanos: deben dar valores parecidos.
- El polo sur de referencia debe mostrar luz y contacto intermitentes a lo largo del año.
