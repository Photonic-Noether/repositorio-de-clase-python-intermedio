from ciudades import CIUDADES


def buscador_ciudades(ciudad: str) -> tuple[float, float]:
    return CIUDADES[ciudad.lower()]
