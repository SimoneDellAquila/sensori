"""Report testuale delle letture."""
from statistiche import media


def riga_report(nome, valori):
    return f"{nome}: media {media(valori):.1f}"
