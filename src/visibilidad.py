"""Visibilidad del Sol y de la Tierra hora a hora, y métricas por sitio."""

import numpy as np
import pandas as pd

# Radio aparente del disco visto desde la Luna (grados).
RADIO_SOL = 0.27
RADIO_TIERRA = 0.95


def visible(elevacion, acimut, horizonte, radio_deg: float = 0.0):
    """True en las horas en que el cuerpo queda por encima del horizonte del sitio.

    horizonte es la pareja (acimuts, angulos) que devuelve relieve.horizonte.
    Con radio_deg > 0 cuenta como visible en cuanto asoma el borde del disco.
    """
    acimuts, angulos = horizonte
    tope = np.interp(acimut, acimuts, angulos, period=360)  # 0° y 360° son el mismo punto
    return np.asarray(elevacion) + radio_deg > tope


def racha_mas_larga(serie_visible) -> int:
    """Número máximo de horas seguidas sin visibilidad (noche o silencio más largo)."""
    s = pd.Series(np.asarray(serie_visible, dtype=bool))
    tramo = (s != s.shift()).cumsum()
    largos = (~s).groupby(tramo).sum()  # en tramos visibles suma 0
    return int(largos.max()) if len(largos) else 0


def resumen(df: pd.DataFrame) -> pd.DataFrame:
    """Métricas por sitio: % de luz, % de contacto, luz y contacto a la vez, noche y silencio más largos.

    df lleva una fila por sitio y hora con las columnas sitio, fecha, sol_visible y tierra_visible.
    """
    df = df.sort_values(["sitio", "fecha"]).assign(ambos=lambda d: d["sol_visible"] & d["tierra_visible"])
    g = df.groupby("sitio", sort=False)
    tabla = pd.DataFrame({
        "luz_pct": g["sol_visible"].mean() * 100,
        "contacto_pct": g["tierra_visible"].mean() * 100,
        "luz_y_contacto_h": g["ambos"].sum(),
        "noche_max_h": g["sol_visible"].agg(racha_mas_larga),
        "silencio_max_h": g["tierra_visible"].agg(racha_mas_larga),
    })
    return tabla.round(1).reset_index()
