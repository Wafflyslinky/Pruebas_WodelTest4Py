from operadores_unarios import negar_booleano, negar_numero, invertir_bits

def test_negar_booleano():
    assert negar_booleano(True) == False
    assert negar_booleano(False) == True
    assert negar_booleano(0) == True
    assert negar_booleano(5) == False

def test_negar_numero():
    assert negar_numero(5) == -5
    assert negar_numero(-3) == 3
    assert negar_numero(0) == 0
    assert negar_numero(7) == -7

def test_invertir_bits():
    assert invertir_bits(0) == -1
    assert invertir_bits(5) == -6
    assert invertir_bits(-1) == 0
    assert invertir_bits(7) == -8
