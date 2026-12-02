"""Controlli sull'umidità relativa."""


def umidita_valida(h):
    """True se il valore è un'umidità relativa plausibile (0-100 %)."""
    return 0 <= h <= 100
