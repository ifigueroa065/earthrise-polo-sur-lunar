"""Lectura del relieve LRO LOLA (LDEM_80S_80M) y cálculo del horizonte de cada sitio.

Antes de programar, leer el archivo .LBL: factor de escala, desplazamiento
(radio de referencia 1 737.4 km) y parámetros de la proyección polar
estereográfica.
"""

RADIO_LUNA_KM = 1737.4
LADO_PIXELES = 7600
METROS_POR_PIXEL = 80


def cargar(ruta: str):
    """Carga el .IMG como arreglo de NumPy de 7 600 × 7 600 (enteros de 16 bits)."""
    raise NotImplementedError


def a_pixel(lat: float, lon: float):
    """Convierte latitud y longitud a (columna, fila) en la proyección polar estereográfica."""
    raise NotImplementedError


def horizonte(relieve, lat: float, lon: float, n_acimuts: int = 720,
              alcance_km: float = 150, altura_m: float = 2):
    """Ángulo de elevación del horizonte en cada acimut, con la curvatura de la Luna."""
    raise NotImplementedError
