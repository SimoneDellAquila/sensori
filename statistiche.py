"""Statistiche sulle letture dei sensori."""


def media(valori):
    if not valori:
        return None
    return sum(valori) / len(valori)
