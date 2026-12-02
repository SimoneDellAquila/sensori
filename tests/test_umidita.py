from umidita import umidita_valida


def test_limiti():
    assert umidita_valida(0) and umidita_valida(100)
    assert not umidita_valida(101)
