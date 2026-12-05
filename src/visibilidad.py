"""Visibilidad del Sol y de la Tierra hora a hora, y métricas por sitio."""


def visible(elevacion, acimut, horizonte):
    """True en las horas en que el cuerpo queda por encima del horizonte del sitio."""
    raise NotImplementedError


def racha_mas_larga(serie_visible):
    """Número máximo de horas seguidas sin visibilidad (noche o silencio más largo)."""
    raise NotImplementedError


def resumen(df):
    """Métricas por sitio: % de luz, % de contacto, luz y contacto a la vez, noche y silencio más largos."""
    raise NotImplementedError
