"""Descarga y lectura de efemérides de NASA JPL Horizons.

Para cada sitio y cada cuerpo (Sol '10', Tierra '399') se pide el acimut y la
elevación aparentes, hora a hora durante un año, con el observador en la
superficie lunar. Cada respuesta se guarda en data/raw/ como CSV para no
volver a pedirla.
"""

API_URL = "https://ssd.jpl.nasa.gov/api/horizons.api"

INICIO = "2027-01-01"
FIN = "2028-01-01"
PASO = "1 h"


def parametros(cuerpo: str, lat: float, lon: float, alt_km: float = 0.0) -> dict:
    """Parámetros del pedido a Horizons para un cuerpo visto desde un sitio lunar."""
    return {
        "format": "text",
        "COMMAND": f"'{cuerpo}'",
        "CENTER": "'coord@301'",
        "COORD_TYPE": "'GEODETIC'",
        "SITE_COORD": f"'{lon},{lat},{alt_km}'",
        "MAKE_EPHEM": "'YES'",
        "EPHEM_TYPE": "'OBSERVER'",
        "START_TIME": f"'{INICIO}'",
        "STOP_TIME": f"'{FIN}'",
        "STEP_SIZE": f"'{PASO}'",
        "QUANTITIES": "'4'",
        "CSV_FORMAT": "'YES'",
    }


def descargar(sitio_id: str, cuerpo: str, lat: float, lon: float):
    """Pide las efemérides a Horizons y las guarda en data/raw/<sitio_id>_<cuerpo>.csv."""
    raise NotImplementedError


def leer(sitio_id: str, cuerpo: str):
    """Lee el CSV guardado y devuelve un DataFrame con fecha, acimut y elevación."""
    raise NotImplementedError
