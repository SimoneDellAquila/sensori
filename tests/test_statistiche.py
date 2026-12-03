from statistiche import media


def test_media():
    assert media([20, 22, 24]) == 22


def test_minimo():
    from statistiche import minimo
    assert minimo([3, 1, 2]) == 1


def test_massimo():
    from statistiche import massimo
    assert massimo([3, 1, 2]) == 3
