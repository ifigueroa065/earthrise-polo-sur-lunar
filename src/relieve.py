"""Lectura del relieve LRO LOLA (LDEM_80S_80M) y cálculo del horizonte de cada sitio.

Datos del archivo .LBL:
- 7 600 × 7 600 píxeles, enteros de 16 bits little-endian (LSB_INTEGER).
- Altura en metros = DN × 0.5, sobre una esfera de 1 737.4 km.
- Proyección polar estereográfica centrada en el polo sur, 80 m por píxel,
  centro en el píxel 3 799.5 (fila y columna, contando desde 0).
- Longitud positiva hacia el este.
"""

import numpy as np

RADIO_LUNA_KM = 1737.4
LADO_PIXELES = 7600
METROS_POR_PIXEL = 80
ESCALA_DN = 0.5
CENTRO_PIXEL = 3799.5

_R = RADIO_LUNA_KM * 1000  # metros


def cargar(ruta: str):
    """Carga el .IMG como arreglo de NumPy de 7 600 × 7 600 (enteros de 16 bits).

    Usa memmap: solo se leen del disco las zonas que se consultan.
    """
    return np.memmap(ruta, dtype="<i2", mode="r", shape=(LADO_PIXELES, LADO_PIXELES))


def a_pixel(lat, lon):
    """Convierte latitud y longitud (grados) a (columna, fila) en la proyección polar estereográfica.

    Acepta números o arreglos. Devuelve valores decimales, contando desde 0.
    """
    lat, lon = np.radians(lat), np.radians(lon)
    r = 2 * _R * np.tan((np.pi / 2 + lat) / 2) / METROS_POR_PIXEL
    return CENTRO_PIXEL + r * np.sin(lon), CENTRO_PIXEL - r * np.cos(lon)


def altura(relieve, lat, lon):
    """Altura del terreno en metros en el píxel más cercano (NaN fuera del mapa)."""
    columna, fila = a_pixel(lat, lon)
    c = np.rint(np.atleast_1d(columna)).astype(int)
    f = np.rint(np.atleast_1d(fila)).astype(int)
    dentro = (c >= 0) & (c < LADO_PIXELES) & (f >= 0) & (f < LADO_PIXELES)
    h = np.full(c.shape, np.nan)
    h[dentro] = relieve[f[dentro], c[dentro]] * ESCALA_DN
    return h


def _destino(lat, lon, acimuts, distancias_m):
    """Puntos a los que se llega desde (lat, lon) por círculo máximo: matriz acimut × distancia."""
    lat1, lon1 = np.radians(lat), np.radians(lon)
    a = np.radians(acimuts)[:, None]
    d = (distancias_m / _R)[None, :]
    lat2 = np.arcsin(np.sin(lat1) * np.cos(d) + np.cos(lat1) * np.sin(d) * np.cos(a))
    lon2 = lon1 + np.arctan2(np.sin(a) * np.sin(d) * np.cos(lat1),
                             np.cos(d) - np.sin(lat1) * np.sin(lat2))
    return np.degrees(lat2), np.degrees(lon2)


def horizonte(relieve, lat: float, lon: float, n_acimuts: int = 720,
              alcance_km: float = 150, altura_m: float = 2):
    """Ángulo de elevación del horizonte (grados) en cada acimut, con la curvatura de la Luna.

    En cada dirección se avanza de 80 en 80 m hasta alcance_km y se toma el mayor
    ángulo con que se ve el terreno desde un punto a altura_m sobre el suelo.
    Devuelve (acimuts, angulos); acimut desde el norte en sentido horario, como Horizons.
    """
    acimuts = np.arange(n_acimuts) * 360 / n_acimuts
    distancias = np.arange(METROS_POR_PIXEL, alcance_km * 1000 + 1, METROS_POR_PIXEL, dtype=float)
    lat2, lon2 = _destino(lat, lon, acimuts, distancias)
    radio_pto = _R + altura(relieve, lat2, lon2)
    radio_obs = _R + altura(relieve, lat, lon)[0] + altura_m

    theta = distancias / _R  # ángulo central entre el sitio y cada punto
    horizontal = radio_pto * np.sin(theta)
    vertical = radio_pto * np.cos(theta) - radio_obs  # incluye la caída por curvatura
    angulos = np.degrees(np.arctan2(vertical, horizontal))
    return acimuts, np.nanmax(angulos, axis=1)
