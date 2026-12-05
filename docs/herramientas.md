# Herramientas utilizadas

## Resumen

| Herramienta | Versión mínima | Para qué se usa |
|---|---|---|
| Python | 3.10 | Lenguaje del análisis |
| Pandas | 2.0 | Tablas: carga, limpieza, unión, resúmenes y ranking |
| NumPy | 1.24 | Relieve binario, horizonte y visibilidad con arreglos vectorizados |
| Matplotlib | 3.7 | Todas las gráficas y mapas |
| Requests | 2.31 | Pedidos a la API de JPL Horizons |
| Jupyter Notebook | 7.0 | Análisis de inicio a fin, reproducible |
| Git y GitHub | — | Control de versiones |

## Pandas

| Función | Dónde se usa |
|---|---|
| `pd.read_csv` | Leer `sitios.csv` y las efemérides de Horizons |
| `pd.to_datetime` | Convertir la columna de fecha |
| `DataFrame.merge` | Unir Sol y Tierra por sitio y hora |
| `groupby` | Métricas por sitio y por mes; rachas de horas sin Sol o sin Tierra |
| `resample` | Resumen mensual |
| `pivot_table` | Tabla sitio × mes para el mapa de calor |
| `shift`, `cumsum` | Detectar el inicio de cada racha |
| `sort_values` | Ranking de sitios |
| `to_csv` | Guardar tablas en `data/processed/` |

## NumPy

| Función | Dónde se usa |
|---|---|
| `np.fromfile`, `reshape` | Leer el relieve de LOLA (7 600 × 7 600, enteros de 16 bits) |
| `np.linspace`, `np.arange` | Acimuts y distancias de muestreo |
| `np.sin`, `np.cos`, `np.tan`, `np.arctan2`, `np.radians`, `np.degrees` | Proyección polar y ángulos |
| `np.max` | Horizonte = ángulo máximo del terreno |
| `np.interp` | Horizonte en el acimut exacto del Sol o la Tierra |
| Comparaciones vectorizadas (`>`) | Visible / no visible para las 8 760 horas a la vez |

## Matplotlib

| Función | Gráfica |
|---|---|
| `plt.bar` | % de luz y contacto por sitio |
| `plt.imshow` + `colorbar` | Mapa de calor por mes; mapa del relieve |
| `plt.plot` | Serie de tiempo de elevación |
| `subplot(projection="polar")` | Perfil del horizonte con la trayectoria del Sol |
| `savefig` | Exportar a `figures/` |

## Temas técnicos adicionales

| Tema | Por qué hizo falta |
|---|---|
| API de JPL Horizons | Pedir posiciones del Sol y la Tierra desde un punto de la superficie lunar |
| Formato PDS (`.IMG` + `.LBL`) | Leer el relieve binario con su escala y desplazamiento |
| Proyección polar estereográfica | Ubicar cada sitio en la imagen del relieve |
| Horizonte con curvatura | Calcular qué tapa el terreno a 150 km, donde la curvatura de la Luna ya importa |
