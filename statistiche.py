"""Statistiche sulle letture dei sensori."""


def media(valori):
    if not valori:
        return None
    return sum(valori) / len(valori)


def minimo(valori):
    """Valore minimo delle letture."""
    return min(valori)


def massimo(valori):
    """Valore massimo delle letture."""
    return max(valori)
