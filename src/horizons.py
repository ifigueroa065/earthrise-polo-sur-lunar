"""Descarga y lectura de efemérides de NASA JPL Horizons.

Para cada sitio y cada cuerpo (Sol '10', Tierra '399') se pide el acimut y la
elevación aparentes, hora a hora durante un año, con el observador en la
superficie lunar. Cada respuesta se guarda en data/raw/ como CSV para no
volver a pedirla.

Convenciones de Horizons: acimut desde el norte en sentido horario, elevación
sin refracción (la Luna no tiene atmósfera), fechas en UT.
"""

from pathlib import Path

import pandas as pd
import requests

API_URL = "https://ssd.jpl.nasa.gov/api/horizons.api"

INICIO = "2027-01-01 00:00"
FIN = "2027-12-31 23:00"  # Horizons incluye la hora final: 8 760 horas
PASO = "1 h"

NOMBRES = {"10": "sol", "399": "tierra"}
DATA_RAW = Path(__file__).resolve().parent.parent / "data" / "raw"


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


def ruta(sitio_id: str, cuerpo: str) -> Path:
    """Archivo de la efeméride: data/raw/<sitio_id>_<sol|tierra>.csv."""
    return DATA_RAW / f"{sitio_id}_{NOMBRES.get(cuerpo, cuerpo)}.csv"


def _tabla(texto: str) -> pd.DataFrame:
    """Extrae la tabla entre $$SOE y $$EOE de la respuesta de Horizons."""
    if "$$SOE" not in texto:
        raise RuntimeError("Horizons no devolvió una tabla:\n" + texto[-1500:])
    bloque = texto.split("$$SOE", 1)[1].split("$$EOE", 1)[0]
    filas = []
    for linea in bloque.strip().splitlines():
        # fecha, marca de día, marca lunar, acimut, elevación
        campos = [c.strip() for c in linea.split(",")]
        filas.append((campos[0], float(campos[3]), float(campos[4])))
    df = pd.DataFrame(filas, columns=["fecha", "acimut", "elevacion"])
    df["fecha"] = pd.to_datetime(df["fecha"], format="%Y-%b-%d %H:%M")
    return df


def descargar(sitio_id: str, cuerpo: str, lat: float, lon: float, forzar: bool = False) -> Path:
    """Pide las efemérides a Horizons y las guarda en data/raw/<sitio_id>_<cuerpo>.csv.

    Si el archivo ya existe no se vuelve a pedir, salvo con forzar=True.
    """
    destino = ruta(sitio_id, cuerpo)
    if destino.exists() and not forzar:
        return destino
    respuesta = requests.get(API_URL, params=parametros(cuerpo, lat, lon), timeout=180)
    respuesta.raise_for_status()
    df = _tabla(respuesta.text)
    destino.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(destino, index=False)
    return destino


def leer(sitio_id: str, cuerpo: str) -> pd.DataFrame:
    """Lee el CSV guardado y devuelve un DataFrame con fecha, acimut y elevación."""
    return pd.read_csv(ruta(sitio_id, cuerpo), parse_dates=["fecha"])
