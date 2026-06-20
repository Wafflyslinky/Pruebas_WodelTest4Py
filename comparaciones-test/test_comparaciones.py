from comparaciones import es_mayor, es_menor, es_igual, es_diferente, es_mayor_o_igual, es_menor_o_igual

def test_es_mayor():
    assert es_mayor(5, 3) == True
    assert es_mayor(3, 5) == False
    assert es_mayor(4, 4) == False

def test_es_menor():
    assert es_menor(3, 5) == True
    assert es_menor(5, 3) == False
    assert es_menor(4, 4) == False

def test_es_igual():
    assert es_igual(4, 4) == True
    assert es_igual(3, 5) == False
    assert es_igual(0, 0) == True

def test_es_diferente():
    assert es_diferente(3, 5) == True
    assert es_diferente(4, 4) == False
    assert es_diferente(0, 1) == True

def test_es_mayor_o_igual():
    assert es_mayor_o_igual(5, 3) == True
    assert es_mayor_o_igual(4, 4) == True
    assert es_mayor_o_igual(2, 5) == False

def test_es_menor_o_igual():
    assert es_menor_o_igual(3, 5) == True
    assert es_menor_o_igual(4, 4) == True
    assert es_menor_o_igual(5, 2) == False
